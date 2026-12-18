
from odoo import models, fields, api
from odoo.exceptions import ValidationError


class MatriculaCurs(models.Model):
    _name = 'matricula.curs'
    _description = 'Curs'

    name = fields.Char(required=True)
    data_inici = fields.Date(required=True)
    data_fi = fields.Date(required=True)
    edat_minima = fields.Integer(required=True, default=18)
    capacitat_maxima = fields.Integer(required=True, default=20)

    _sql_constraints = [
        ('capacitat_positiva', 'CHECK(capacitat_maxima > 0)',
         'La capacitat ha de ser superior a zero.')
    ]

    @api.constrains('data_inici', 'data_fi')
    def _check_dates(self):
        for record in self:
            if record.data_fi < record.data_inici:
                raise ValidationError(
                    'La data de fi no pot ser anterior a la data inicial.'
                )


class MatriculaAlumne(models.Model):
    _name = 'matricula.alumne'
    _description = 'Alumne'

    name = fields.Char(required=True)
    nif = fields.Char(required=True)
    edat = fields.Integer(required=True)

    _sql_constraints = [
        ('nif_unique', 'UNIQUE(nif)', 'El NIF ja existeix.'),
        ('edat_positiva', 'CHECK(edat > 0)',
         'L’edat ha de ser superior a zero.')
    ]


class MatriculaInscripcio(models.Model):
    _name = 'matricula.inscripcio'
    _description = 'Inscripcio'

    curs_id = fields.Many2one('matricula.curs', required=True)
    alumne_id = fields.Many2one(
        'matricula.alumne',
        required=True,
        domain="[('id', 'in', alumne_elegible_ids)]"
    )
    data_inscripcio = fields.Date(
        required=True,
        default=fields.Date.today
    )

    alumne_elegible_ids = fields.Many2many(
        'matricula.alumne',
        compute='_compute_alumne_elegible_ids',
        store=False
    )

    @api.depends(
        'curs_id',
        'curs_id.edat_minima',
        'curs_id.inscripcio_ids',
        'curs_id.inscripcio_ids.alumne_id'
    )
    def _compute_alumne_elegible_ids(self):
        for record in self:
            if not record.curs_id:
                record.alumne_elegible_ids = False
                continue

            inscrits = record.curs_id.inscripcio_ids.mapped(
                'alumne_id'
            ).ids

            record.alumne_elegible_ids = self.env[
                'matricula.alumne'
            ].search([
                ('edat', '>=', record.curs_id.edat_minima),
                ('id', 'not in', inscrits)
            ])

    @api.constrains('curs_id', 'data_inscripcio')
    def _check_data(self):
        for record in self:
            if not (
                record.curs_id.data_inici
                <= record.data_inscripcio
                <= record.curs_id.data_fi
            ):
                raise ValidationError(
                    'La data d’inscripció està fora del període del curs.'
                )

    @api.constrains('curs_id', 'alumne_id')
    def _check_edat(self):
        for record in self:
            if record.alumne_id.edat < record.curs_id.edat_minima:
                raise ValidationError(
                    'L’alumne no compleix l’edat mínima.'
                )

    @api.constrains('curs_id')
    def _check_capacitat(self):
        for record in self:
            total = self.search_count([
                ('curs_id', '=', record.curs_id.id)
            ])
            if total > record.curs_id.capacitat_maxima:
                raise ValidationError(
                    'El curs ha arribat a la capacitat màxima.'
                )
