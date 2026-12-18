
from odoo import models, fields


class RPGClasse(models.Model):
    _name = 'rpg.classe'
    _description = 'Classes RPG'

    name = fields.Char(string='Nom', required=True)
    descripcio = fields.Text(string='Descripció')

    personatge_ids = fields.One2many(
        'rpg.personatge', 'classe_id', string='Personatges'
    )


class RPGHabilitat(models.Model):
    _name = 'rpg.habilitat'
    _description = 'Habilitats RPG'

    name = fields.Char(string='Nom', required=True)
    descripcio = fields.Text(string='Descripció')
    nivell = fields.Integer(string='Nivell', default=1)

    personatge_id = fields.Many2one(
        'rpg.personatge', string='Personatge'
    )


class RPGMissio(models.Model):
    _name = 'rpg.missio'
    _description = 'Missions RPG'

    name = fields.Char(string='Nom', required=True)
    descripcio = fields.Text(string='Descripció')

    state = fields.Selection([
        ('activa', 'Activa'),
        ('completada', 'Completada'),
        ('cancelada', 'Cancel·lada')
    ], string='Estat', default='activa')

    progres = fields.Float(string='Progrés', default=0)

    personatge_ids = fields.Many2many(
        'rpg.personatge', string='Personatges'
    )


class RPGPersonatge(models.Model):
    _name = 'rpg.personatge'
    _description = 'Personatges RPG'
    _order = 'nivell desc'

    name = fields.Char(string='Nom', required=True)
    image = fields.Image(
        string='Imatge',
        max_width=512,
        max_height=512
    )

    classe_id = fields.Many2one(
        'rpg.classe', string='Classe'
    )

    nivell = fields.Integer(string='Nivell', default=1)
    vida = fields.Integer(string='Vida', default=100)
    mana = fields.Integer(string='Mana', default=100)
    experiencia = fields.Integer(string='Experiència', default=0)

    legendary = fields.Boolean(string='Llegendari')

    state = fields.Selection([
        ('nou', 'Nou'),
        ('actiu', 'Actiu'),
        ('bloquejat', 'Bloquejat')
    ], string='Estat', default='nou')

    habilitat_ids = fields.Many2many(
        'rpg.habilitat', string='Habilitats'
    )

    habilitat_propia_ids = fields.One2many(
        'rpg.habilitat',
        'personatge_id',
        string='Habilitats pròpies'
    )

    missio_ids = fields.Many2many(
        'rpg.missio', string='Missions'
    )

    missio_principal_id = fields.Many2one(
        'rpg.missio',
        string='Missió principal',
        domain=[('state', '=', 'activa')]
    )

    historial = fields.Text(string='Historial')
