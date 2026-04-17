def test_manager_initialization(manager_headless):
    """Valida que el manager inicie con los 29 agentes y el mundo cargado."""
    assert len(manager_headless.entities) == 5 # Usamos 5 por la fixture
    assert manager_headless.tick_count == 0
    assert manager_headless.entities[0]["position"] == 0
    assert manager_headless.entities[0]["hunger"] == 100.0

def test_manager_tick_progression(manager_headless):
    """Valida que los ticks avancen y el estado del mundo cambie."""
    manager_headless.run_tick()
    assert manager_headless.tick_count == 1
    
    # Después de un tick, el hambre debe haber bajado para todos los agentes vivos
    for agent in manager_headless.entities.values():
        assert agent["hunger"] < 100.0
