from odoo import api, fields, models
from odoo.exceptions import UserError


class CreateDealWizard(models.TransientModel):
    _name = "create.deal.wizard"
    _description = "Create Deals from Contacts"

    # A. The fields shown in the popup
    partner_ids = fields.Many2many("res.partner", string="Contacts", required=True)
    deal_title = fields.Char(required=True, default="New deal")
    user_id = fields.Many2one(
        "res.users", string="Salesperson",
        default=lambda self: self.env.user,
        domain=[("share", "=", False)],
    )
    team_id = fields.Many2one("crm.team", string="Sales Team")
    expected_revenue = fields.Float(string="Expected Revenue (per deal)")
    skip_existing = fields.Boolean(
        string="Skip contacts with an open deal", default=True,
    )

    # B. Runs when the popup opens
    @api.model
    def default_get(self, fields_list):
        values = super().default_get(fields_list)
        if self.env.context.get("active_model") == "res.partner":
            ids = self.env.context.get("active_ids", [])
            values["partner_ids"] = [fields.Command.set(ids)]
        return values

    # C. Runs when you click "Create Deals"
    def action_create_deals(self):
        self.ensure_one()
        Lead = self.env["crm.lead"]
        partners = self.partner_ids

        if self.skip_existing:
            open_deals = Lead.search([
                ("type", "=", "opportunity"),
                ("partner_id", "in", partners.ids),
                ("won_status", "=", "pending"),
            ])
            partners -= open_deals.partner_id

        if not partners:
            raise UserError(self.env._("All selected contacts already have an open deal."))

        vals_list = []
        for partner in partners:
            vals = {
                "name": f"{self.deal_title} - {partner.display_name}",
                "type": "opportunity",
                "partner_id": partner.id,
                "user_id": self.user_id.id,
                "expected_revenue": self.expected_revenue,
            }
            if self.team_id:
                vals["team_id"] = self.team_id.id
            vals_list.append(vals)

        deals = Lead.create(vals_list)

        return {
            "type": "ir.actions.act_window",
            "name": self.env._("Created Deals"),
            "res_model": "crm.lead",
            "view_mode": "list,form",
            "domain": [("id", "in", deals.ids)],
        }