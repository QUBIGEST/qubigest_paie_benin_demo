from odoo import models, fields, api

class PaieDemo(models.Model):
    _name = 'qubigest.paie.demo'
    _description = 'Fiche de Paie Bénin (Démo)'

    name = fields.Char(string='Référence', required=True, default='PAIE-DEMO/001')
    employee_name = fields.Char(string='Nom Employé', required=True)
    salaire_base = fields.Float(string='Salaire de Base', required=True)
    prime = fields.Float(string='Prime', default=0.0)
    salaire_brut = fields.Float(string='Salaire Brut', compute='_compute_brut', store=True)
    retenue_demo = fields.Float(string='Retenue Démo (5%)', compute='_compute_retenue', store=True)
    salaire_net = fields.Float(string='Salaire Net', compute='_compute_net', store=True)
    state = fields.Selection([
        ('draft', 'Brouillon'),
        ('done', 'Validé'),
    ], string='Statut', default='draft')

    @api.depends('salaire_base', 'prime')
    def _compute_brut(self):
        for rec in self:
            rec.salaire_brut = rec.salaire_base + rec.prime

    @api.depends('salaire_brut')
    def _compute_retenue(self):
        for rec in self:
            # Démo simplifiée : 5% fixe, pas le vrai calcul CNSS / ITS
            rec.retenue_demo = rec.salaire_brut * 0.05

    @api.depends('salaire_brut', 'retenue_demo')
    def _compute_net(self):
        for rec in self:
            rec.salaire_net = rec.salaire_brut - rec.retenue_demo

    def action_valider(self):
        self.write({'state': 'done'})