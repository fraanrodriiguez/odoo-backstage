# BackStage Rent · Módulo de alquileres para Odoo

**Alumno/a:** *Francisco Rodríguez olías* · SGE · 2.º DAM · IES El Majuelo

## Apartado 0 · Mi instalación de Odoo

## Apartado 1 · Mi módulo `backstage_rent`

### 1. Modelos y campos

#### `backstage.equipo`

| Campo | Tipo | Para qué sirve |
|---|---|---|
| `name` | `Char` | *Guarda el nombre* |
| `categoria` | `Selection` | *Permite elegir la categoría del equipo* |
| `precio_dia` | `Float` | *Guarda el precio por día* |
| `estado` | `Selection` | *Permite elegir el estado del equipo* |
| `imagen` | `Image` | *Guarda una imagen del equipo* |
| `alquiler_ids` | `One2many` | *Alquileres relacionados con el equipo* |
| `active` | `Boolean` | *Guarda si el equipo esta activo o no* |
| `notas` | `Text` | *Guarda informaciń adicional* |
| `fecha_compra` | `Date` | *guarda la fecha de cuando se compró un equipo* |

#### `backstage.alquiler`

| Campo | Tipo | Para qué sirve |
|---|---|---|
| `equipo_id` | `Many2one` | *Guarda el equipo que se va a alquilar* |
| `cliente_id` | `Many2one` | *Guarda el cliente que realiza el alquiler* |
| `fecha_inicio` y `fecha_fin` | `Date` | *Guardan la fecha de inicio y de fin de un alquiler* |
| `estado` | `Selection` | *Permite elegir el estado del alquiler* |
| `dias` | `Integer` | *Guarda el número de días que dura un alquiler* |
| `total` | `Float` | *Guarda el precio total* |
### 2. Cómo se calcula el total

_compute_total es un método que calcula un valor a partir de unos campos dados antes.  
@api.depends es el que indica los campos con los cuales el método _compute_total va a calcular. Se recalcula automáticamente cuando cambian los campos en el @api.depends.

```
def _compute_total(self):
        for alquiler in self:
            if alquiler.fecha_inicio and alquiler.fecha_fin:
                alquiler.dias = (alquiler.fecha_fin - alquiler.fecha_inicio).days + 1
            else:
                alquiler.dias = 0
            alquiler.total = alquiler.dias * alquiler.equipo_id.precio_dia
```

### 3. Consultas con `odoo shell`

```
# ------------------------------------------------------------------------------------------------
# Consulta 1:
equipos.search_count([('precio_dia', '>=', 50)]) 
(resultado = 3)
#Explicación: Del modelo equipos buscame y cuenta cuantos registros cumplen la condición del dominio (que precio_dia de cada equipo es mayor o igual que 50)
# ------------------------------------------------------------------------------------------------

# Consulta 2:
alquileres.search([('estado', '!=', 'en curso')]).mapped('fecha_fin')
(resultado = [datetime.date(2026, 12, 3), datetime.date(2026, 12, 4), datetime.date(2026, 11, 23), datetime.date(2026, 12, 3)])
Explicación: Del modelo alquiler busca los registros cuyo estado sea diferente de 'En curso' y damelo en una lista con todas las fechas_fin (el mapped)
# ------------------------------------------------------------------------------------------------

# Consulta 3:
alquileres.search([]).read(['equipo_id'])
(resultado = [{'id': 1, 'equipo_id': (2, 'Canon R6')}, {'id': 2, 'equipo_id': (5, 'Kit micros Rode')}, {'id': 3, 'equipo_id': (1, 'Sony FX3')}, {'id': 4, 'equipo_id': (2, 'Canon R6')}])
Explicación: Del modelo alquiler buscame y lee todos los registros de equipo_id, devolviendo una lista de diccionarios que contengan el id y el campo equipo_id.
# ------------------------------------------------------------------------------------------------
```

### 4. Capturas

![Catálogo de equipos](docs/catalogo.png)

![Formulario de un alquiler con su total](docs/alquiler.png)

### 1. Mi equipo, el sistema operativo y la base de datos

| | |
|---|---|
| Sistema operativo de mi equipo | *Ubuntu del aula* |
| Sistema operativo dentro del contenedor de Odoo | *Ubuntu 24.04.5 LTS* |
| Gestor de base de datos y versión | *psql (PostgreSQL) 16.16 (Debian 16.16-1.pgdg13+1)* |
| Versión de Odoo y puerto | *odoo:19.0 ports:"8070:8069"* |

*Porque así nos quitamos de configurar las dependencias, como por ejemplo python, que es lo que usamos y no tenemos que configurar manualmente nada.*

### 2. Arquitectura

```text
Navegador ──puerto _8070:8069_──▶ contenedor _odoo_ ────────────────▶ contenedor _services_
                                   │                                         │
                                volumen - odoo_web_data:/var/lib/odoo        |
                                        - ./addons:/mnt/extra-addons      volumen - odoo_db_data:/var/lib/postgresql/data
```

*Cliente: Hace que el usuario puede interactuar con el sistema.  
Servidor de Aplicaciones: La lógica del sistema.  
Capa de datos: Organiza la información con tablas.*

### 3. Comprobación y copia de seguridad

![docker compose ps](docs/ps.png)

*Me hace una lista de los contenedores que tengo en docker, pudiendo ver así las principales características de cada uno de ellos y si están activos o no.*

*Copia de Seguridad:  
Nombre: backstage_2026-11-25_14-46-07.zip  
Tamaño: 2,0 MB (2047765 bytes)  
Guardado en: /home/alumno/Documentos/DOCUMENTOS_FRO*

### 4. Licencia

*Odoo Community es de código abierto y gratuita mientras que Odoo Enterprise es de pago e incluye muchas funciones como por ejemplo, el soporte oficial. La licencia LGPL-3 permite usar, modificar y distribuir los módulos libremente pero tendrás que liberar el código fuente siempre que lo distribuyas.*

### 5. Incidencias

| Issue | Problema | Causa | Solución |
|---|---|---|---|
| *[#1](enlace a la issue)* | | | |
