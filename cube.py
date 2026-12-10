import pyvista as pv

# Создать куб
mesh = pv.Cube()

# Создать сцену и добавить куб
pl = pv.Plotter()
pl.add_mesh(mesh, color="red", show_edges=True, edge_color="green", line_width=13)

# Показать окно
pl.show()