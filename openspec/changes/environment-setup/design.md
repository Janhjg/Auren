# DESIGN: Gestión de Dependencias

Se ha seleccionado un stack moderno y eficiente:
- **Simulación:** `numpy` para el Músculo.
- **Narrativa:** `llama-cpp-python` + `outlines` para el Alma.
- **Memoria:** `chromadb`.
- **UI:** `rich` + `textual`.

La instalación se realizará sobre el `venv` existente en la raíz para aislar las versiones.
