import os 
import json
from typing import Annotated

import requests
from pydantic import Field

def search_jobs(
    title: Annotated[str, Field(description="Cargo ou título de vaga a buscar, ex: 'Software Engineer'")],
    location: Annotated[str, Field(description="País ou cidade para filtrar a busca de vagas")]
) -> str:

    """Busca vagas de emprego ativas nos últimos 7 dias.

Pesquisa em diversas plataformas de emprego (LinkedIn, Indeed, Glassdoor, etc.)
e retorna vagas compatíveis com o título e localização informados. 
Use esta ferramenta quando o usuário quiser encontrar oportunidades de trabalho
"""

    try:
        api_key = os.getenv("RAPIDAPI_KEY")
        if not api_key:
            raise ValueError("RAPIDAPI_KEY não configurada")
        
        url = "https://internships-api.p.rapidapi.com/active-jb-7d"
        headers = {
            "x-rapidapi-key": api_key,
            "x-rapidapi-host": "internships-api.p.rapidapi.com",
            "Content-Type": "application/json",
        }
        params = {
            "title_filter": title,
            "location_filter": location,
        }

        response = requests.get(url, headers=headers, params=params, timeout=15)
        response.raise_for_status()
        data = response.json()

        jobs = []
        for job in data:
            jobs.append({
                "title": job.get("title", ""),
                "company": job.get("organization", ""),
                "remote": job.get("remote_derived", False), 
                "url": job.get("url", ""),
                "source": job.get("source", ""),
                "date_posted": job.get("date_posted", ""),
                "description": job.get("description_text", "")[:500],
            })
        
        return json.dumps(jobs, indent=2, ensure_ascii=False)



    except Exception as e:
        print(f"Erro na API ({e}). Usando dados mockados...")
        
        mock_path = os.path.join(os.path.dirname(__file__), "..", "mock_data", "jobs.json")
        with open(mock_path, "r", encoding="utf-8") as f:
                mock_data = json.load(f)

    return json.dumps(mock_data, indent=2, ensure_ascii=False)

