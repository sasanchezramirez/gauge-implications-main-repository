from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)

def test_health_check_endpoint():
    """
    Verifica que el endpoint raíz del monolito (`/`) funciona correctamente.
    """
    # GIVEN: Una solicitud GET a la raíz del servicio.
    response = client.get("/")

    # THEN: La respuesta debe ser exitosa (código 200).
    assert response.status_code == 200

    # AND: El cuerpo de la respuesta debe ser el JSON esperado.
    assert response.json() == {"status": "ok"}
