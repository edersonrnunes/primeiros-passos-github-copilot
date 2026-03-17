"""
High School Management System API

A super simple FastAPI application that allows students to view and sign up
for extracurricular activities at Mergington High School.
"""

from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import RedirectResponse
import os
from pathlib import Path

app = FastAPI(title="Mergington High School API",
              description="API for viewing and signing up for extracurricular activities")

# Mount the static files directory
current_dir = Path(__file__).parent
app.mount("/static", StaticFiles(directory=os.path.join(Path(__file__).parent,
          "static")), name="static")

# In-memory activity database
activities = {
   "Clube de Xadrez": {
      "description": "Aprenda estratégias e participe de torneios de xadrez",
      "schedule": "Sextas, 15h30 - 17h",
      "max_participants": 12,
      "participants": ["michael@mergington.edu", "daniel@mergington.edu"]
   },
   "Aula de Programação": {
      "description": "Aprenda fundamentos de programação e desenvolva projetos de software",
      "schedule": "Terças e quintas, 15h30 - 16h30",
      "max_participants": 20,
      "participants": ["emma@mergington.edu", "sophia@mergington.edu"]
   },
   "Educação Física": {
      "description": "Educação física e atividades esportivas",
      "schedule": "Segundas, quartas e sextas, 14h - 15h",
      "max_participants": 30,
      "participants": ["john@mergington.edu", "olivia@mergington.edu"]
   },
   "Time de Futebol": {
      "description": "Treinos e partidas amistosas para estudantes de todos os níveis",
      "schedule": "Terças e quintas, 16h - 18h",
      "max_participants": 22,
      "participants": ["alex@mergington.edu", "maria@mergington.edu"]
   },
   "Clube de Corrida": {
      "description": "Corridas em grupo para melhorar o condicionamento e a saúde",
      "schedule": "Sábados, 9h - 10h30",
      "max_participants": 25,
      "participants": ["linda@mergington.edu", "bruno@mergington.edu"]
   },
   "Oficina de Teatro": {
      "description": "Técnicas de atuação, improvisação e produção de pequenas peças",
      "schedule": "Quartas, 17h - 18h30",
      "max_participants": 18,
      "participants": ["nina@mergington.edu", "carlos@mergington.edu"]
   },
   "Clube de Pintura": {
      "description": "Exploração de técnicas artísticas com tinta, aquarela e desenho",
      "schedule": "Sextas, 16h - 17h30",
      "max_participants": 15,
      "participants": ["ana@mergington.edu", "victor@mergington.edu"]
   },
   "Clube de Ciências": {
      "description": "Experimentos práticos e discussões sobre descobertas científicas",
      "schedule": "Segundas, 17h - 18h30",
      "max_participants": 20,
      "participants": ["sara@mergington.edu", "juan@mergington.edu"]
   },
   "Clube de Robótica": {
      "description": "Projetos com robôs e programação de sistemas autônomos",
      "schedule": "Quintas, 17h - 18h30",
      "max_participants": 16,
      "participants": ["lucas@mergington.edu", "carla@mergington.edu"]
   }
}


@app.get("/")
def root():
    return RedirectResponse(url="/static/index.html")


@app.get("/activities")
def get_activities():
    return activities


@app.post("/activities/{activity_name}/signup")
def signup_for_activity(activity_name: str, email: str):
    """Sign up a student for an activity"""
    # Validate activity exists
    if activity_name not in activities:
        raise HTTPException(status_code=404, detail="Atividade não encontrada")

    # Get the specific activity
    activity = activities[activity_name]

    # Prevent duplicate sign-ups
    if email in activity["participants"]:
        raise HTTPException(status_code=400, detail="Estudante já está inscrito nesta atividade")

    # Add student
    activity["participants"].append(email)
    return {"message": f"{email} inscrito(a) em {activity_name} com sucesso"}
