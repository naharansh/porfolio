from odoo import fields, models


class ITProjectLink(models.Model):
    _name = "portfolio.it_project_link"
    _description = "IT Project Link"
    _order = "sequence, id"

    sequence = fields.Integer(string="Sequence", default=10, index=True)
    tag_id = fields.Many2one(
        "crm.tag",
        string="Tag",
        required=True,
        ondelete="restrict",
        help="Select a tag for this link.",
    )
    url = fields.Char(
        string="Link",
        required=True,
        help="URL for this tag / project resource.",
    )
    name = fields.Char(string="Description")
    project_id = fields.Many2one(
        "portfolio.it_project",
        string="Project",
        index=True,
        ondelete="cascade",
        required=True,
    )
