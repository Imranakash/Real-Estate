from odoo import models, fields, api
from odoo.exceptions import ValidationError


class PropertyType(models.Model):
    _name = "real.estate.property.type"
    _description = "Property Type"

    name = fields.Char(string="Property Type", required=True)
    description = fields.Char(string="Description")


class RealEstateAgent(models.Model):
    _name = "real.estate.agent"
    _description = "Property Agent"

    name = fields.Char(string="Agent Name", required=True)
    phone = fields.Char(string="Phone")
    email = fields.Char(string="Email")

    # One2many → One agent can handle many properties
    property_ids = fields.One2many(
        "real.estate.property", "agent_id", string="Properties"
    )

    # Many2many → Agents can collaborate on multiple properties
    collaboration_property_ids = fields.Many2many(
        "real.estate.property", "property_agent_rel",
        "agent_id", "property_id", string="Collaborations"
    )


class Property(models.Model):
    _name = "real.estate.property"
    _description = "Real Estate Property"

    name = fields.Char(string="Property Name", required=True)
    property_type_id = fields.Many2one(
        "real.estate.property.type", string="Property Type"
    )

    available_from = fields.Date(string="Available From")
    price = fields.Float(string="Price")
    size = fields.Float(string="Size (sq ft)")

    state = fields.Selection([
        ("draft", "Draft"),
        ("available", "Available"),
        ("sold", "Sold"),
        ("cancelled", "Cancelled")
    ], string="Status", default="draft")

    furnished = fields.Boolean(string="Is Furnished?")
    active = fields.Boolean(string="Active", default=True)

    # Relation with Agent
    agent_id = fields.Many2one(
        "real.estate.agent", string="Agent", ondelete="set null"
    )

    collaborator_ids = fields.Many2many(
        "real.estate.agent", "property_agent_rel",
        "property_id", "agent_id", string="Collaborators"
    )

    # Commission
    commission_rate = fields.Float(
        string="Commission Rate (%)", default=5.0
    )
    commission_amount = fields.Float(
        string="Commission Amount", compute="_compute_commission", store=True
    )

    expected_price = fields.Float(string="Expected Price")
    selling_price = fields.Float(string="Selling Price")

    def print_property_report(self):
        return self.env.ref('real_estate.report_property_pdf').report_action(self)

    # ---------- COMPUTE ----------
    @api.depends("price", "commission_rate")
    def _compute_commission(self):
        for record in self:
            record.commission_amount = (
                record.price * record.commission_rate / 100
                if record.price else 0.0
            )

    # ---------- ONCHANGE ----------
    @api.onchange("price", "commission_rate")
    def _onchange_price(self):
        if self.price and self.commission_rate:
            self.commission_amount = self.price * self.commission_rate / 100

    @api.constrains('selling_price', 'expected_price')
    def _check_selling_vs_expected(self):
        for rec in self:
            if rec.selling_price and rec.expected_price:
                if rec.selling_price < rec.expected_price:
                    raise ValidationError(
                        "Selling price (%.2f) cannot be lower than expected price (%.2f)." % (
                            rec.selling_price, rec.expected_price
                        )
                    )

    _sql_constraints = [
        (
            'selling_gte_expected',
            'CHECK (selling_price >= expected_price OR selling_price IS NULL OR expected_price IS NULL)',
            'Selling price must not be lower than expected price.'
        ),
    ]
