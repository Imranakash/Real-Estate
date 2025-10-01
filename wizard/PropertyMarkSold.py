from odoo import models, fields, api, _

class PropertyMarkSoldWizard(models.TransientModel):
    _name = "property.mark.sold.wizard"
    _description = "Wizard: Mark Properties as Sold"

    step = fields.Selection([
        ('select', 'Select Properties'),
        ('confirm', 'Confirm Action'),
    ], default='select', string="Step")

    property_ids = fields.Many2many(
        'real.estate.property',
        string="Properties",
        domain=[('state', '=', 'new')],
        help="Only properties with 'New' status can be selected."
    )

    def action_next(self):
        """ Move to confirmation step """
        self.ensure_one()
        self.step = 'confirm'
        return {
            'type': 'ir.actions.act_window',
            'res_model': 'property.mark.sold.wizard',
            'res_id': self.id,
            'view_mode': 'form',
            'target': 'new',
        }

    def action_confirm(self):
        """ Mark selected properties as sold """
        for prop in self.property_ids:
            prop.state = 'sold'
        return {'type': 'ir.actions.act_window_close'}
