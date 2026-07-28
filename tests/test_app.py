from src.app import CitaMedica

def test_agendar():
    assert "confirmada" in CitaMedica().agendar("Juan","2026-08-01")
