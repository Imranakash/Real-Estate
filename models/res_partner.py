from odoo import models, fields, api


class ResPartner(models.Model):
    _inherit = 'res.partner'

    is_real_estate_agent = fields.Boolean(string='Is Real Estate Agent')
    agent_rating = fields.Selection([
        ('0', '0'), ('1', '1'), ('2', '2'), ('3', '3'), ('4', '4'), ('5', '5')
    ], string='Agent Rating')
    agent_id = fields.Many2one('real.estate.agent', string='Agent Record', ondelete='set null')

    # @api.model
    # def create(self, vals):
    #     partner = super(ResPartner, self).create(vals)
    #     try:
    #         if vals.get('is_real_estate_agent') and not vals.get('agent_id'):
    #             agent = self.env['real.estate.agent'].create({
    #                 'name': partner.name or vals.get('name'),
    #                 'phone': partner.phone,
    #                 'email': partner.email,
    #             })
    #             partner.agent_id = agent.id
    #     except Exception:
    #         pass
    #     return partner
    @api.model
    def create(self, vals_list):
        # Ensure vals_list is always a list
        if isinstance(vals_list, dict):
            vals_list = [vals_list]

        # Call super with the list
        records = super(ResPartner, self).create(vals_list)

        # Add custom logic here if needed

        return records

    # def write(self, vals):
    #     res = super(ResPartner, self).write(vals)
    #     for p in self:
    #         if p.is_real_estate_agent and not p.agent_id:
    #             agent = self.env['real.estate.agent'].create({
    #                 'name': p.name,
    #                 'phone': p.phone,
    #                 'email': p.email,
    #             })
    #             p.agent_id = agent.id
    #     return res
    def write(self, vals):
        res = super(ResPartner, self).write(vals)
        # custom logic here
        return res