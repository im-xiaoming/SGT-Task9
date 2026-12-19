# Chạy trong odoo shell của odoo2: tạo rule nhận webhook lead từ 8069
getter = (
    "model.search([('referred', '=', 'odoo8069:%s' % payload.get('_id'))], limit=1) or "
    "model.create({"
    "'name': payload.get('name') or 'Lead từ Odoo 8069', "
    "'type': payload.get('type') or 'lead', "
    "'contact_name': payload.get('contact_name') or False, "
    "'partner_name': payload.get('partner_name') or False, "
    "'email_from': payload.get('email_from') or False, "
    "'phone': payload.get('phone') or False, "
    "'expected_revenue': payload.get('expected_revenue') or 0, "
    "'description': payload.get('description') or False, "
    "'referred': 'odoo8069:%s' % payload.get('_id')})"
)
Rule = env['base.automation']
rule = Rule.search([('name', '=', 'receive_lead_from_8069')], limit=1)
vals = {
    'name': 'receive_lead_from_8069',
    'model_id': env.ref('crm.model_crm_lead').id,
    'trigger': 'on_webhook',
    'record_getter': getter,
    'log_webhook_calls': True,
}
if rule:
    rule.write(vals)
else:
    rule = Rule.create(vals)
if not rule.action_server_ids:
    env['ir.actions.server'].create({
        'name': 'Ghi chú nguồn 8069',
        'model_id': rule.model_id.id,
        'base_automation_id': rule.id,
        'usage': 'base_automation',
        'state': 'code',
        'code': "record.message_post(body='Lead nhận qua webhook từ Odoo 8069 (%s)' % record.referred)",
    })
env.cr.commit()
print('UUID=' + rule.webhook_uuid)
