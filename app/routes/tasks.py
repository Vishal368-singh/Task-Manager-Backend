from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from datetime import datetime
from app.database import get_db
from app.models import Task, Project, User, ProjectMember
from app.schemas import TaskCreate, TaskResponse, TaskUpdate
from app.utils.response import success_response, paginated_response
from app.utils.dependencies import get_current_user

router = APIRouter()


def check_project_access(project_id: str, user_id: str, db: Session):
    """Check if user has access to project"""
    project = db.query(Project).filter(Project.id == project_id).first()
    
    if not project:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Project not found")
    
    if project.owner_id != user_id and not any(
        m.user_id == user_id for m in project.members
    ):
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Access denied")
    
    return project


@router.get("")
async def get_all_tasks(
    page: int = Query(1, ge=1),
    page_size: int = Query(10, ge=1, le=100),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get all tasks"""
    # Get tasks from projects user has access to
    user_projects = db.query(Project).filter(
        (Project.owner_id == current_user.id) |
        (Project.members.any(ProjectMember.user_id == current_user.id))
    ).all()
    
    project_ids = [p.id for p in user_projects]
    
    tasks = db.query(Task).filter(Task.project_id.in_(project_ids)).offset(
        (page - 1) * page_size
    ).limit(page_size).all()
    
    total = db.query(Task).filter(Task.project_id.in_(project_ids)).count()
    
    task_responses = [TaskResponse.from_orm(t).dict() for t in tasks]
    return paginated_response(task_responses, total, page, page_size)


@router.get("/{task_id}")
async def get_task(
    task_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get task by ID"""
    task = db.query(Task).filter(Task.id == task_id).first()
    
    if not task:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")
    
    # Check access
    check_project_access(task.project_id, current_user.id, db)
    
    return success_response(TaskResponse.from_orm(task).dict())


@router.post("")
async def create_task(
    task_data: TaskCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Create a new task"""
    # Check project access
    check_project_access(task_data.project_id, current_user.id, db)
    
    db_task = Task(
        project_id=task_data.project_id,
        title=task_data.title,
        description=task_data.description,
        priority=task_data.priority,
        status=task_data.status,
        due_date=task_data.due_date,
        assigned_to=task_data.assigned_to,
        created_by=current_user.id
    )
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    
    return success_response(TaskResponse.from_orm(db_task).dict())


@router.put("/{task_id}")
async def update_task(
    task_id: str,
    task_data: TaskUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Update a task"""
    task = db.query(Task).filter(Task.id == task_id).first()
    
    if not task:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")
    
    # Check access
    check_project_access(task.project_id, current_user.id, db)
    
    if task_data.title:
        task.title = task_data.title
    if task_data.description is not None:
        task.description = task_data.description
    if task_data.priority:
        task.priority = task_data.priority
    if task_data.status:
        task.status = task_data.status
    if task_data.due_date:
        task.due_date = task_data.due_date
    if task_data.assigned_to is not None:
        task.assigned_to = task_data.assigned_to
    
    db.commit()
    db.refresh(task)
    
    return success_response(TaskResponse.from_orm(task).dict())


@router.delete("/{task_id}")
async def delete_task(
    task_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Delete a task"""
    task = db.query(Task).filter(Task.id == task_id).first()
    
    if not task:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")
    
    # Check access
    check_project_access(task.project_id, current_user.id, db)
    
    db.delete(task)
    db.commit()
    
    return success_response({"message": "Task deleted successfully"})


@router.get("/assigned/me")
async def get_my_tasks(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get user's assigned tasks"""
    tasks = db.query(Task).filter(Task.assigned_to == current_user.id).all()
    return success_response([TaskResponse.from_orm(t).dict() for t in tasks])


@router.get("/overdue")
async def get_overdue_tasks(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get overdue tasks"""
    now = datetime.utcnow()
    
    # Get tasks from projects user has access to
    user_projects = db.query(Project).filter(
        (Project.owner_id == current_user.id) |
        (Project.members.any(ProjectMember.user_id == current_user.id))
    ).all()
    
    project_ids = [p.id for p in user_projects]
    
    tasks = db.query(Task).filter(
        (Task.project_id.in_(project_ids)) &
        (Task.due_date < now) &
        (Task.status != "completed")
    ).all()
    
    return success_response([TaskResponse.from_orm(t).dict() for t in tasks])


@router.get("/stats")
async def get_dashboard_stats(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get dashboard statistics"""
    # Get projects user is involved in
    user_projects = db.query(Project).filter(
        (Project.owner_id == current_user.id) |
        (Project.members.any(ProjectMember.user_id == current_user.id))
    ).all()
    
    project_ids = [p.id for p in user_projects]
    
    # Statistics
    total_projects = len(user_projects)
    total_tasks = db.query(Task).filter(Task.project_id.in_(project_ids)).count()
    completed_tasks = db.query(Task).filter(
        Task.project_id.in_(project_ids),
        Task.status == "completed"
    ).count()
    assigned_tasks = db.query(Task).filter(
        Task.assigned_to == current_user.id
    ).count()
    
    return success_response({
        "totalProjects": total_projects,
        "totalTasks": total_tasks,
        "completedTasks": completed_tasks,
        "assignedTasks": assigned_tasks
    })
