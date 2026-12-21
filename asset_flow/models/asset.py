from odoo import fields, models


class AssetFlowAsset(models.Model):
    _name = "asset.flow.asset"
    _description = "AssetFlow Asset"
    _inherit = ["mail.thread", "mail.activity.mixin"]
    _order = "asset_tag, name"

    name = fields.Char(required=True, tracking=True)
    asset_tag = fields.Char(
        required=True,
        copy=False,
        default=lambda self: self.env["ir.sequence"].next_by_code("asset.flow.asset") or "New",
        tracking=True,
    )
    serial_number = fields.Char(copy=False, tracking=True)
    category_id = fields.Many2one(
        "asset.flow.asset.category",
        required=True,
        tracking=True,
    )
    department_id = fields.Many2one(
        "asset.flow.department",
        tracking=True,
    )
    current_employee_id = fields.Many2one(
        "asset.flow.employee",
        string="Assigned Employee",
        tracking=True,
    )
    state = fields.Selection(
        [
            ("available", "Available"),
            ("allocated", "Allocated"),
            ("reserved", "Reserved"),
            ("maintenance", "Under Maintenance"),
            ("retired", "Retired"),
            ("lost", "Lost"),
            ("disposed", "Disposed"),
        ],
        default="available",
        required=True,
        tracking=True,
    )
    pre_maintenance_state = fields.Char(
        copy=False,
        readonly=True,
        help="Asset state recorded before the current maintenance work began.",
    )
    location = fields.Char(tracking=True)
    purchase_date = fields.Date()
    purchase_value = fields.Monetary(currency_field="currency_id")
    currency_id = fields.Many2one(
        "res.currency",
        default=lambda self: self.env.company.currency_id,
    )
    notes = fields.Text()
    active = fields.Boolean(default=True)
    is_shared = fields.Boolean(
        string="Is Shared/Bookable",
        default=False,
        tracking=True,
        help="If true, this asset can be booked by employees.",
    )
    condition = fields.Selection(
        [
            ("new", "New"),
            ("good", "Good"),
            ("fair", "Fair"),
            ("poor", "Poor"),
        ],
        default="new",
        tracking=True,
    )

    request_ids = fields.One2many(
        "asset.flow.asset.request",
        "asset_id",
        string="Requests",
    )
    booking_ids = fields.One2many(
        "asset.flow.resource.booking",
        "asset_id",
        string="Bookings",
    )
    maintenance_ids = fields.One2many(
        "asset.flow.maintenance",
        "asset_id",
        string="Maintenance",
    )
    assignment_history_ids = fields.One2many(
        "asset.flow.assignment.history",
        "asset_id",
        string="Assignment History",
    )
    audit_line_ids = fields.One2many(
        "asset.flow.audit.line",
        "asset_id",
        string="Audit Lines",
    )

    def action_make_available(self):
        for record in self:
            record.state = "available"
            record.current_employee_id = False

    def action_set_maintenance(self):
        for record in self:
            record.state = "maintenance"

    def action_set_allocated(self, employee_id):
        for record in self:
            record.state = "allocated"
            record.current_employee_id = employee_id

    def action_set_lost(self):
        for record in self:
            record.state = "lost"

    def action_set_retired(self):
        for record in self:
            record.state = "retired"

    def action_set_disposed(self):
        for record in self:
            record.state = "disposed"

