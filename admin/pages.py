"""Pages of the signed-in panel: overview, first import, accounts."""

from typing import Annotated

from fastapi import APIRouter, Depends, Form, Request
from fastapi.responses import RedirectResponse

from admin.security import (
    AccountsDep,
    AdminDep,
    CsrfDep,
    RepositoryDep,
    UserDep,
    flash,
    render,
    require_user,
)
from wiki.loader import read_content
from wiki.storage.accounts import DISCORD_ID, AccountError
from wiki.storage.schema import Role, State

router = APIRouter(dependencies=[Depends(require_user)])


@router.get("/")
def overview(request: Request, user: UserDep, repository: RepositoryDep):
    draft = repository.load_content(State.DRAFT, strict=False)
    published = repository.load_content(State.PUBLISHED, strict=False)
    statuses = {(s.kind, s.key): s for s in repository.statuses()}
    labels = {a.key: a.label for a in draft.content.attributes}
    agents = [
        {
            "key": agent.key,
            "name": agent.name,
            "attribute": labels.get(agent.attribute, agent.attribute),
            "status": statuses.get(("agent", agent.key)),
        }
        for agent in draft.content.agents
    ]
    return render(
        request,
        "overview.html",
        user=user,
        agents=agents,
        counts={
            "draft": len(draft.content.agents),
            "published": len(published.content.agents),
            "attributes": len(draft.content.attributes),
        },
        versions={state.value: repository.version(state) for state in State},
        problems=draft.problems + published.problems,
        empty=repository.is_empty(),
    )


@router.post("/content/import", dependencies=[CsrfDep])
def import_bundled_content(request: Request, user: AdminDep, repository: RepositoryDep) -> RedirectResponse:
    """First run: load the JSON content bundled with the bot into an empty database."""
    if not repository.is_empty():
        flash(request, "База вже має вміст, імпорт не потрібен.", "error")
    else:
        content = read_content()
        repository.import_content(content, author=user.author)
        flash(
            request,
            f"Імпортовано {len(content.attributes)} стихій і {len(content.agents)} агентів "
            "(чернетки й опубліковане).",
        )
    return RedirectResponse("/", status_code=303)


@router.get("/accounts")
def accounts_page(request: Request, user: AdminDep, accounts: AccountsDep):
    return render(request, "accounts.html", user=user, accounts=accounts.list_accounts(), roles=list(Role))


@router.post("/accounts", dependencies=[CsrfDep])
def save_account(
    request: Request,
    user: AdminDep,
    accounts: AccountsDep,
    discord_id: Annotated[str, Form()],
    role: Annotated[Role, Form()],
    display_name: Annotated[str, Form()] = "",
) -> RedirectResponse:
    discord_id = discord_id.strip()
    if not DISCORD_ID.match(discord_id):
        flash(request, "Discord ID має складатися з 17–20 цифр.", "error")
    elif discord_id == accounts.owner_id:
        flash(request, "Власник завжди адміністратор.", "error")
    else:
        try:
            accounts.save(discord_id, role, display_name=display_name, added_by=user.author)
        except AccountError as error:
            flash(request, str(error), "error")
        else:
            flash(request, f"Збережено: {display_name.strip() or discord_id} — {role.value}.")
    return RedirectResponse("/accounts", status_code=303)


@router.post("/accounts/{discord_id}/delete", dependencies=[CsrfDep])
def delete_account(request: Request, discord_id: str, user: AdminDep, accounts: AccountsDep) -> RedirectResponse:
    try:
        accounts.remove(discord_id)
    except AccountError:
        flash(request, "Цей обліковий запис не можна видалити.", "error")
    else:
        flash(request, f"Доступ для {discord_id} скасовано.")
    return RedirectResponse("/accounts", status_code=303)
