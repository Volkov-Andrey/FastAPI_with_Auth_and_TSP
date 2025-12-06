from fastapi import APIRouter
from app.schemas.graph import GraphInput, PathResult
from app.services.tsp import solve_tsp
import logging

logger = logging.getLogger(__name__)

router = APIRouter()

@router.post("/shortest-path/", response_model=PathResult)
def find_shortest_path(input_data: GraphInput):
    logger.debug(f"Received input: {input_data}")
    return solve_tsp(input_data.graph)