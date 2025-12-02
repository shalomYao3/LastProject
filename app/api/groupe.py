from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import async_sessionmaker, AsyncSession


from app.db.session import init_session
from app.core.security import get_current_user
from app.schemas.groupe import GroupCreate, GroupOut, UserGroupAdd, UserGroupRemove, TaskAssign
from app.schemas.taches import TaskOut
from app.services.groupe import GroupeServices

groupe_router = APIRouter(prefix="/groups", tags=["groups"], dependencies=[Depends(get_current_user)])



@groupe_router.post("/", response_model=GroupOut)
async def create_group_endpoint(
    payload: GroupCreate,
    Session: async_sessionmaker[AsyncSession] = Depends(init_session)
):
    """ Création d’un groupe"""
    group = await GroupeServices.create_group(Session, payload)
    return group

@groupe_router.get("/{group_id}", response_model=GroupOut)
async def get_group(group_id: int, Session: async_sessionmaker[AsyncSession] = Depends(init_session)):
    return await GroupeServices.get_detail_groupe(group_id, Session)

@groupe_router.get("/users/{group_id}")
async def get_all_users_from_group(group_id: int, Session: async_sessionmaker[AsyncSession] = Depends(init_session)):
    return await GroupeServices.get_users_of_groupe(group_id, Session)



@groupe_router.get("/", response_model=list[GroupOut])
async def list_groups_endpoint(user = Depends(get_current_user),Session: async_sessionmaker[AsyncSession] = Depends(init_session)):
    """Liste des groupes"""
    return await GroupeServices.list_groups(Session, user.id)


@groupe_router.post("/users")
async def add_user_endpoint(
    payload: UserGroupAdd,
    Session: async_sessionmaker[AsyncSession] = Depends(init_session)
):
    """Ajout d’un utilisateur dans un groupe"""
    membership = await GroupeServices.add_user_to_group(Session, payload)
    return {
        "group_id": membership.group_id,
        "user_id": membership.user_id,
        "role": membership.role,
    }


@groupe_router.delete("/users")
async def remove_user_endpoint(
    payload: UserGroupRemove,
    Session: async_sessionmaker[AsyncSession] = Depends(init_session)
):
    """Retrait d’un utilisateur d’un groupe"""
    ok = await GroupeServices.remove_user_from_group(Session, payload)
    if not ok:
        raise HTTPException(status_code=404, detail="Membership not found")
    return {"removed": ok}

 
@groupe_router.post("/tasks", response_model=TaskOut)
async def assign_task_endpoint(
    payload: TaskAssign,
    Session: async_sessionmaker[AsyncSession] = Depends(init_session)
):
    """Association d’une tâche à un groupe"""
    task = await GroupeServices.assign_task_to_group(Session, payload)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task


@groupe_router.get("/{group_id}/tasks", response_model=list[TaskOut])
async def list_tasks_endpoint(group_id: int, Session: async_sessionmaker[AsyncSession] = Depends(init_session)):
    """Affichage des tâches d’un groupe"""
    return await GroupeServices.list_group_tasks(Session, group_id)
