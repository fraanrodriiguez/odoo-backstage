from odoo import api, models, fields #api tarea los decoradores, le dice a Odoo cuando ejecutar un método

class Alquiler(models.Model):
    _name = 'backstage.alquiler' #Odoo crea en PostgreSQL una tabla con este nombre (backstage_alquiler)
    _description = 'Alquiler de equipo'
    _rec_name = 'equipo_id'
    equipo_id = fields.Many2one('backstage.equipo', string='Equipo', required=True) #Un equipo puede tener muchos alquileres
    cliente_id = fields.Many2one('res.partner', string='Cliente', required=True) #Un cliente puede tener muchos alquileres
    fecha_inicio = fields.Date(string='Desde', required=True, default=fields.Date.context_today)
    fecha_fin = fields.Date(string='Hasta', required=True)
    estado = fields.Selection([
        ('presupuesto', 'Presupuesto'),
        ('en_curso', 'En curso'),
        ('devuelto', 'Devuelto'),
    ], string='Estado', default='presupuesto')
    precio_dia = fields.Float(related='equipo_id.precio_dia', string='Precio por día')
    #related. un campo relacionado. muestra en el alquiler el precio del equipo entrando por el Many2one equipo_id, así si cambio el precio en el equipo directamente se cambia en el alquiler
    dias = fields.Integer(string='Días', compute='_compute_total', store=True)
    #compute indica que es un campo calculado (el valor no le indica nadie a mano, se calcula en un método)
    total = fields.Float(string='Total (€)', compute='_compute_total', store=True)
    # este método solo se ejecuta cuando existe una fecha de inicio y de fin y un precio por día
    tipo_cliente = fields.Selection(related='cliente_id.tipo_cliente', string='Tipo de cliente', store=True)
    @api.depends('fecha_inicio', 'fecha_fin', 'equipo_id.precio_dia')
    def _compute_total(self):
        for alquiler in self:
            if alquiler.fecha_inicio and alquiler.fecha_fin:
                alquiler.dias = (alquiler.fecha_fin - alquiler.fecha_inicio).days + 1
            else:
                alquiler.dias = 0
            alquiler.total = alquiler.dias * alquiler.equipo_id.precio_dia