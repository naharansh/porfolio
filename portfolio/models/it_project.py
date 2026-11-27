from odoo import api, fields, models
from odoo.exceptions import ValidationError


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
    screenshot_ids = fields.One2many(
        "portfolio.it_project_screenshot",
        "project_id",
        string="Screenshots",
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
    social_twitter = fields.Char(string="X Account")
    social_facebook = fields.Char(string="Facebook Account")
    social_github = fields.Char(string="GitHub Account")
    social_linkedin = fields.Char(string="LinkedIn Account")
    social_youtube = fields.Char(string="Youtube Account")
    social_instagram = fields.Char(string="Instagram Account")
    social_tiktok = fields.Char(string="TikTok Account")
    social_discord = fields.Char(string="Discord Account")

    @api.constrains("screenshot_ids")
    def _check_max_screenshots(self):
        for project in self:
            if len(project.screenshot_ids) > 5:
                raise ValidationError("You can upload a maximum of 5 screenshots per project.")
