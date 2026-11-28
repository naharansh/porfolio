from odoo import api, fields, models


class ITProject(models.Model):
    _name = "portfolio.it_project"
    _inherit = ["image.mixin", "mail.thread", "mail.activity.mixin"]
    _description = "IT Project"
    _order = "name"

    name = fields.Char(string="Project Name", required=True, index=True, tracking=True)
    image_1920 = fields.Image(string="Thumbnail", max_width=1920, max_height=1920)
    tag_ids = fields.Many2many(
        "crm.tag",
        string="Tags",
        help="Tags associated with this project.",
    )
    link_ids = fields.One2many(
        "portfolio.it_project_link",
        "project_id",
        string="Links",
    )
    category = fields.Selection(
        selection=[
            ("digital_marketing", "Digital Marketing"),
            ("it", "IT"),
            ("graphics", "Graphics"),
        ],
        string="Category",
    )
    project_url = fields.Char(string="Project URL")
    description = fields.Html(string="Description")

    @api.onchange("link_ids")
    def _onchange_link_ids(self):
        link_tags = self.link_ids.mapped("tag_id")
        if link_tags:
            self.tag_ids = [(4, t.id) for t in link_tags]

    @api.model_create_multi
    def create(self, vals_list):
        records = super().create(vals_list)
        for rec in records:
            link_tags = rec.link_ids.mapped("tag_id")
            if link_tags:
                rec.tag_ids = [(4, t.id) for t in link_tags]
        return records

    def write(self, vals):
        res = super().write(vals)
        if "link_ids" in vals:
            for rec in self:
                link_tags = rec.link_ids.mapped("tag_id")
                if link_tags:
                    rec.tag_ids = [(4, t.id) for t in link_tags]
        return res
