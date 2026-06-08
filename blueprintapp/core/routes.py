from flask import redirect, url_for, Blueprint, render_template
from flask_login import current_user

bp_core = Blueprint(
    'bp_core',
    __name__,
    template_folder='templates'
)

@bp_core.route("/")
def index():

    print("AUTENTICADO:", current_user.is_authenticated)

    if not current_user.is_authenticated:
        return redirect(url_for("auth.login"))

    return render_template("core/index.html")