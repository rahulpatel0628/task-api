from fastapi import FastAPI,HTTPException,status,Query
from pydantic import BaseModel
from typing import Optional

app = FastAPI(title="Task API",version="1.0")

class CreateTask(BaseModel):
    title: str

class UpdateTask(BaseModel):
    title: Optional[str] = None
    done: Optional[bool] = None

tasks = [
    {
        'id':1,
        'title':'learn python',
        'done':False
    },
    {
        'id':2,
        'title':'learn Java',
        'done':False
    },
    {
        'id':3,
        'title':'learn cpp',
        'done':False
    }
]

initial_task = [task.copy() for task in tasks]

@app.get('/')
def home():
    return { "name": "Task API", "version": "1.0", "endpoints": ["/tasks"] }

@app.get('/health')
def health():
    return {"status":"ok"}

@app.get('/tasks')
def get_tasks():
    return tasks

@app.get('/tasks/{task_id}')
def get_task(task_id: int):
    for task in tasks:
        if task['id']==task_id:
            return task
    raise HTTPException(status_code=404,detail=f"Task {task_id} not found")

@app.post('/tasks',status_code=status.HTTP_201_CREATED)
def create_task(task: CreateTask):
    if task.title.strip()=="":
        raise HTTPException(status_code=400,detail="Task cannot be empty")
    new_task={
        'id':max([t['id'] for t in tasks],default=0) + 1,
        'title':task.title,
        'done':False
    }
    tasks.append(new_task)
    return new_task

@app.put('/tasks/{task_id}')
def update_task(task_id: int, update: UpdateTask):
    for task in tasks:
        if task['id']==task_id:
            if update.title is None and update.done is None:
                raise HTTPException(status_code=400,detail="TItle or Done")
            if update.title is not None:
                if update.title.strip()=="":
                    raise HTTPException(status_code=400,detail="Title cannot be empty")
                task['title']=update.title
            if update.done is not None:
                task['done']=update.done
            return task
    raise HTTPException(status_code=404,detail=f"Task {task_id} not found")

@app.delete('/tasks/{task_id}',status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: int):
    for index,task in enumerate(tasks):
        if task['id']==task_id:
            tasks.pop(index)
        
    raise HTTPException(status_code=404,detail=f"Task {task_id} not found")

@app.get('/tasks')
def get_tasks(done: bool | None=Query(default=None),
              search: str | None=Query(default=None),
              limit: int | None=Query(default=None,ge=1),
              offset:int = Query(default=0,gt=0)):
    result = tasks
    if done is not None:
        result = [task for task in result if task['done']==done]
    if search is not None:
        result = [task for task in result if search.lower() in task['title']]
    if limit is not None:
        result = result[offset:offset + limit]
    else:
        result = result[offset:]
    return result

@app.get('/stat')
def stats():

    total = len(tasks)
    done = [done for done in tasks if tasks['done']]
    return{
        "total":total,
        "done":done,
        "open":total-done
    }

@app.get('/reset')
def reset():
    global tasks
    tasks = [task.copy() for task in initial_task]
    return{
        'messages':'Task Reset Successfully'
    }
