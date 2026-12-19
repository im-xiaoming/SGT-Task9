from odoo import api, fields, models
from odoo.tools import html2plaintext


class CrmLead(models.Model):
    _inherit = "crm.lead"

    summary_notes = fields.Text(string="Notes Summary", compute="_compute_summary_notes")
    summary_event_name = fields.Char(string="Event", compute="_compute_summary_event")
    summary_event_location = fields.Char(string="Event Location", compute="_compute_summary_event")

    @api.depends("description")
    def _compute_summary_notes(self):
        for lead in self:
            lead.summary_notes = html2plaintext(lead.description or "").strip()

    @api.depends(
        "calendar_event_ids.name",
        "calendar_event_ids.start",
        "calendar_event_ids.location",
    )
    def _compute_summary_event(self):
        now = fields.Datetime.now()
        for lead in self:
            events = lead.calendar_event_ids.sorted("start")
            upcoming = events.filtered(lambda e: e.start >= now)
            event = upcoming[:1] or events[-1:]
            lead.summary_event_name = event.name
            lead.summary_event_location = event.location
