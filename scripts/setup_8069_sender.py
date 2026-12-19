# Chạy trong odoo shell của odoo1: thêm action gửi webhook vào rule lead_create
URL = 'http://odoo2:8069/web/hook/3b1f5008-969a-4e91-92c0-2e19f67b9962'
FIELDS = ['name', 'type', 'contact_name', 'partner_name', 'email_from', 'phone', 'expected_revenue', 'description']
rule = env['base.automation'].search([('name', '=', 'lead_create')], limit=1)
assert rule, 'Không tìm thấy rule lead_create'
fields_ids = env['ir.model.fields'].search([('model', '=', 'crm.lead'), ('name', 'in', FIELDS)]).ids
act = rule.action_server_ids.filtered(lambda a: a.state == 'webhook')[:1]
vals = {'webhook_url': URL, 'webhook_field_ids': [(6, 0, fields_ids)]}
if act:
    act.write(vals)
else:
    env['ir.actions.server'].create(dict(vals,
        name='Gửi lead sang Odoo 8070', model_id=rule.model_id.id,
        base_automation_id=rule.id, usage='base_automation', state='webhook'))
env.cr.commit()
print('OK', rule.action_server_ids.mapped('name'))
