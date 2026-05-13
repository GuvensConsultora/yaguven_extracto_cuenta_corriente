from odoo import models, fields, api
from odoo.exceptions import UserError


class ListadoMovimientosWizard(models.TransientModel):
    _name = 'surtecnica.listado.movimientos.wizard'
    _description = 'Wizard Listado de Movimientos de Clientes y Proveedores'

    tipo = fields.Selection(
        [('cliente', 'Cliente'), ('proveedor', 'Proveedor')],
        string='Tipo',
        required=True,
        default='cliente',
    )
    partner_id = fields.Many2one(
        'res.partner',
        string='Partner',
        required=True,
    )
    date_from = fields.Date(
        string='Desde',
        required=True,
        default=lambda self: fields.Date.context_today(self).replace(month=1, day=1),
    )
    date_to = fields.Date(
        string='Hasta',
        required=True,
        default=fields.Date.context_today,
    )
    company_id = fields.Many2one(
        'res.company',
        string='Compañía',
        required=True,
        default=lambda self: self.env.company,
    )

    @api.onchange('tipo')
    def _onchange_tipo(self):
        if not self.partner_id:
            return
        if self.tipo == 'cliente' and not self.partner_id.customer_rank:
            self.partner_id = False
        elif self.tipo == 'proveedor' and not self.partner_id.supplier_rank:
            self.partner_id = False

    def action_print(self):
        self.ensure_one()
        if self.date_from > self.date_to:
            raise UserError("La fecha 'Desde' no puede ser posterior a la fecha 'Hasta'.")
        return self.env.ref(
            'surtecnica_listado_movimientos.action_report_listado_movimientos'
        ).report_action(self)
