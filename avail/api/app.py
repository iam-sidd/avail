from fastapi import FastAPI, HTTPException
from avail.persistence.postgres import PostgresDecisionRepository
from avail.presentation.decision_presenter import present_decision
from fastapi.responses import PlainTextResponse
from avail.presentation.decision_narrative import decision_narrative


app = FastAPI(
    title="AVAIL Read-Only API",
    description="Audit and review interface for AVAIL decisions",
    version="0.1",
)

repo = PostgresDecisionRepository(
    dsn="dbname=avail user=sidd"
)


@app.get("/decisions")
def list_decisions(limit: int = 20):
    return repo.list_decisions(limit=limit)


@app.get("/decisions/{decision_id}")
def get_decision(decision_id: str):
    result = repo.get_decision(decision_id)
    if result is None:
        raise HTTPException(status_code=404, detail="Decision not found")

    overrides = repo.get_overrides(decision_id)

    return present_decision(
        decision=result["decision"],
        explanation=result["explanation"],
        overrides=overrides,
    )


@app.get("/decisions/{decision_id}/overrides")
def get_overrides(decision_id: str):
    return repo.get_overrides(decision_id)

@app.get(
    "/decisions/{decision_id}/narrative",
    response_class=PlainTextResponse,
)
def get_decision_narrative(decision_id: str):
    result = repo.get_decision(decision_id)
    if result is None:
        raise HTTPException(status_code=404, detail="Decision not found")

    overrides = repo.get_overrides(decision_id)

    return decision_narrative(
        decision=result["decision"],
        explanation=result["explanation"],
        overrides=overrides,
    )

