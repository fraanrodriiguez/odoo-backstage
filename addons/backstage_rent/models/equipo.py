from odoo import models, fields #Tarea de Odoo las htas que se van a usar
                                #models: la base para crear un model0 (una tabla)
                                #fields: tipos de campo (las columnas)

class Equipo(models.Model): #Creamos la clase Equipo. El models.Model indica que esta clase hereda de Model
                            #(un modelo con tablas en una base de datos)
    _name = 'backstage.equipo' #Nombre técnico del modelo, odoo crea en PostgreSQL una tabla con este nombre (backstage_equipo)
    _description = 'Equipo audiovisual' # Un nombre legíble para las personas
    name = fields.Char(string='Nombre', required=True)
    categoria = fields.Selection([
        ('camara', 'Cámara'),
        ('luz', 'Iluminación'),
        ('sonido', 'Sonido'),
        ('dron', 'Dron'),
        ], string='Categoría', required=True)
    precio_dia = fields.Float(string='Precio por día')
    estado = fields.Selection([
        ('disponible', 'Disponible'),
        ('alquilado', 'Alquilado'),
        ('reparacion', 'En el taller'),
        ], string='Estado', default='disponible')
    fecha_compra = fields.Date(string="Fecha de Compra")
    # Reto:
    notas = fields.Text(string="Notas")
    # Extra:
    active = fields.Boolean(string="Activo", default="True")
    imagen = fields.Image(string='Foto', max_width=1024, max_height=1024)
    alquiler_ids = fields.One2many('backstage.alquiler', 'equipo_id', string='Alquileres')
    # Esto se lee así: los alquileres cuyo equipo_id es este equipo. Odoo simplmente los está buscando.