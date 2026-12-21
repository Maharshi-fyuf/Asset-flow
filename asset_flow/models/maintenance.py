from odoo import fields, models
from odoo.exceptions import ValidationError


ACTIVE_MAINTENANCE_STATES = ("approved", "assigned", "in_progress")


class AssetFlowMaintenance(models.Model):
    _name = "asset.flow.maintenance"
    _description = "AssetFlow Maintenance"
    _inherit = ["mail.thread", "mail.activity.mixin"]
    _order = "request_date desc, name desc"

    name = fields.Char(
        required=True,
        copy=False,
        default=lambda self: self.env["ir.sequence"].next_by_code("asset.flow.maintenance") or "New",
        tracking=True,
    )
    asset_id = fields.Many2one(
        "asset.flow.asset",
        required=True,
        tracking=True,
    )
    department_id = fields.Many2one(
        related="asset_id.department_id",
        store=True,
        readonly=True,
    )
    requested_by_id = fields.Many2one(
        "asset.flow.employee",
        string="Requested By",
        tracking=True,
    )
    assigned_to_id = fields.Many2one(
        "asset.flow.employee",
        string="Technician",
        tracking=True,
    )
    maintenance_type = fields.Selection(
        [
            ("corrective", "Corrective"),
            ("preventive", "Preventive"),
            ("inspection", "Inspection"),
        ],
        default="corrective",
        required=True,
        tracking=True,
    )
    priority = fields.Selection(
        [
            ("low", "Low"),
            ("normal", "Normal"),
            ("high", "High"),
            ("critical", "Critical"),
        ],
        default="normal",
        required=True,
        tracking=True,
    )
    state = fields.Selection(
        [
            ("pending", "Pending"),
            ("approved", "Approved"),
            ("assigned", "Technician Assigned"),
            ("in_progress", "In Progress"),
            ("resolved", "Resolved"),
            ("cancelled", "Cancelled"),
        ],
        default="pending",
        required=True,
        tracking=True,
    )
    request_date = fields.Datetime(default=fields.Datetime.now, required=True)
    scheduled_date = fields.Datetime()
    resolved_date = fields.Datetime()
    description = fields.Text()
    resolution_notes = fields.Text()

    def action_approve(self):
        for req in self:
            req.state = "approved"
            asset = req.asset_id
            if asset and asset.state != "maintenance":
                asset.pre_maintenance_state = asset.state
                asset.action_set_maintenance()

    def action_assign(self):
        for req in self:
            if not req.assigned_to_id:
                raise ValidationError("Please select a Technician before assigning the maintenance request.")
            req.state = "assigned"

    def action_in_progress(self):
        for req in self:
            req.state = "in_progress"

    def action_resolve(self):
        for req in self:
            was_active = req.state in ACTIVE_MAINTENANCE_STATES
            req.state = "resolved"
            req.resolved_date = fields.Datetime.now()
            if was_active:
                req._restore_asset_after_maintenance()

    def action_cancel(self):
        for req in self:
            was_active = req.state in ACTIVE_MAINTENANCE_STATES
            req.state = "cancelled"
            if was_active:
                req._restore_asset_after_maintenance()

    def _restore_asset_after_maintenance(self):
        self.ensure_one()
        asset = self.asset_id
        if not asset:
            return

        # Record rules can hide another department's request. Check existence only;
        # the asset update still uses the caller's normal access rights.
        if self.sudo().search_count([
            ("asset_id", "=", asset.id),
            ("state", "in", ACTIVE_MAINTENANCE_STATES),
        ], limit=1):
            return

        previous_state = asset.pre_maintenance_state
        if previous_state:
            values = {"pre_maintenance_state": False}
            if asset.state == "maintenance":
                values["state"] = previous_state
            asset.write(values)
