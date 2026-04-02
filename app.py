from flask import Flask, request, session
from flask_graphql import GraphQLView
from flask_session import Session
import graphene
import json
import os
import datetime
import random

app = Flask(__name__)


app.secret_key = os.environ.get("SECRET_KEY", "Shaastra2025_Sup3r_C0mpl3x_S3ss10n_K3y_V3ry_H4rd_T0_Gu3ss_L3t5_H0p3_N0_0n3_Brut3f0rc3s_It_99281!!")
FLAG = os.environ.get("FLAG","cyh{Wh1ch_D3v_L3ft_D3bug_M0d3_F1r3_H1m_m0r3}")


app.config['SESSION_TYPE'] = 'filesystem'
app.config['SESSION_FILE_DIR'] = '/tmp/flask_session'
app.config['SESSION_PERMANENT'] = False
app.config['SESSION_USE_SIGNER'] = True
Session(app)

def get_user_data():
    if 'role' not in session:
        session['username'] = "guest_employee"
        session['role'] = "EMPLOYEE"
        session['metadata'] = '{"theme": "light", "notifications": true}'
    return session

def check_authorization(user_data):
    if user_data.get('role') == 'MANAGER': return True
    try:
        meta = json.loads(user_data.get('metadata'))
        if meta.get('debug_mode') == True: return True
    except: pass
    return False

def generate_fake_logs():
    logs = []
    base_time = datetime.datetime.utcnow()
    for i in range(5):
        t = (base_time - datetime.timedelta(minutes=i*10)).strftime("%H:%M:%S")
        logs.append(f"[{t}] INFO: Health check passed on Node-{random.randint(10,99)}")
    return logs

class Query(graphene.ObjectType):
    me = graphene.String(description="View your current status")
    company_secret = graphene.String(description="Read the Flag (Requires MANAGER role)")
    
    debug_sql_query = graphene.String(query=graphene.String(), description="[DEV ONLY] Execute raw SQL")
    internal_log_viewer = graphene.List(graphene.String, date=graphene.String(), file=graphene.String(), description="View system logs")
    admin_panel_config = graphene.String(token=graphene.String(), description="Retrieve Admin Panel config")
    server_time = graphene.String(description="Get server time")
    list_active_sessions = graphene.List(graphene.String, filter=graphene.String(), description="List active sessions")
    system_version = graphene.String(description="Get API version")

    def resolve_me(self, info):
        u = get_user_data()
        return f"User: {u.get('username')} | Role: {u.get('role')} | Metadata: {u.get('metadata')}"

    def resolve_company_secret(self, info):
        u = get_user_data()
        if u.get('role') == 'MANAGER':
            return FLAG
        else:
            raise Exception("Access Denied: Managers Only.")

    def resolve_debug_sql_query(self, info, query): return "Error: SQL Execution disabled by policy #9021."
    def resolve_internal_log_viewer(self, info, date=None, file=None): return generate_fake_logs()
    def resolve_admin_panel_config(self, info, token=None): return "403 Forbidden: Invalid Token."
    def resolve_server_time(self, info): return datetime.datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S")
    def resolve_list_active_sessions(self, info, filter=None): return ["Session-8821 (Active)", "Session-9912 (Idle)"]
    def resolve_system_version(self, info): return "ShadowAPI v4.2.0-beta"

class UpdateMetadata(graphene.Mutation):
    class Arguments:
        metadata_json = graphene.String(required=True)
    

    ok = graphene.Boolean()

    def mutate(self, info, metadata_json):
        u = get_user_data()
        try:
            new_meta = json.loads(metadata_json)
        except:
             raise Exception("Invalid JSON format.")

        allowed_keys = ["theme", "notifications", "debug_mode"]
        for key in new_meta.keys():
            if key not in allowed_keys:
                raise Exception(f"Invalid Config Key: '{key}'. Allowed keys are: {allowed_keys}")

        session['metadata'] = metadata_json
        return UpdateMetadata(ok=True)

class PromoteToManager(graphene.Mutation):

    new_role = graphene.String()

    def mutate(self, info):
        u = get_user_data()
        if check_authorization(u):
            session['role'] = 'MANAGER'
            return PromoteToManager(new_role='MANAGER')
        else:
            raise Exception("Unauthorized: You must be a Manager or in Debug Mode.")

class ResetPassword(graphene.Mutation):
    class Arguments: 
        email = graphene.String()
    

    status = graphene.String()
    
    def mutate(self, info, email): 
        return ResetPassword(status=f"Reset link sent to {email}.")

class UploadAvatar(graphene.Mutation):
    class Arguments: 
        image_data = graphene.String()
        filename = graphene.String()
    

    url = graphene.String() 
    
    def mutate(self, info, image_data, filename): 
        return UploadAvatar(url="Error: Upload service maintenance.")

class LegacyLogin(graphene.Mutation):
    class Arguments: 
        username = graphene.String()
        password = graphene.String()
    

    token = graphene.String() 
    
    def mutate(self, info, username, password): 
        raise Exception("Legacy Login Deprecated.")

class Mutation(graphene.ObjectType):
    update_metadata = UpdateMetadata.Field()
    promote_to_manager = PromoteToManager.Field()
    reset_password = ResetPassword.Field()
    upload_avatar = UploadAvatar.Field()
    legacy_login = LegacyLogin.Field()

schema = graphene.Schema(query=Query, mutation=Mutation)

app.add_url_rule(
    '/graphql',
    view_func=GraphQLView.as_view('graphql', schema=schema, graphiql=True)
)

@app.route('/')
def index():
    return """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Shadow Enterprises | Future Infrastructure</title>
        <style>
            body { margin: 0; font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif; color: #333; background-color: #fff; }
            header { background: #fff; padding: 20px 50px; display: flex; justify-content: space-between; align-items: center; box-shadow: 0 2px 5px rgba(0,0,0,0.05); }
            .logo { font-weight: bold; font-size: 24px; color: #134E5E; letter-spacing: -1px; }
            nav a { text-decoration: none; color: #666; margin-left: 30px; font-size: 14px; font-weight: 500; }
            .hero { background: linear-gradient(135deg, #134E5E 0%, #71B280 100%); color: white; padding: 100px 50px; text-align: center; }
            .hero h1 { font-size: 48px; margin-bottom: 20px; }
            .hero p { font-size: 18px; max-width: 600px; margin: 0 auto 40px auto; opacity: 0.9; }
            .btn { background: white; color: #134E5E; padding: 15px 30px; text-decoration: none; border-radius: 4px; font-weight: bold; display: inline-block; transition: transform 0.2s; cursor: default; }
            .btn:hover { transform: scale(1.05); }
            .features { padding: 80px 50px; display: flex; justify-content: center; gap: 50px; text-align: center; }
            .feature-box { max-width: 300px; }
            .feature-box h3 { margin-bottom: 10px; }
            .feature-box p { color: #666; line-height: 1.6; }
            footer { background: #f8f9fa; padding: 40px 50px; text-align: center; color: #999; font-size: 12px; border-top: 1px solid #eee; }
        </style>
    </head>
    <body>
        <header>
            <div class="logo">Shadow Enterprises</div>
            <nav>
                <a href="#">Solutions</a><a href="#">Enterprise</a><a href="#">About Us</a><a href="#">Contact</a>
            </nav>
        </header>
        <section class="hero">
            <h1>Building the Digital Future.</h1>
            <p>Shadow Enterprises provides secure, scalable infrastructure for the next generation of global business. </p>
            <a href="#" class="btn">Get Started</a>
        </section>
        <section class="features">
            <div class="feature-box"><h3>Cloud Native</h3><p>Built for resilience and speed.</p></div>
            <div class="feature-box"><h3>Data Secure</h3><p>Industry-leading protection.</p></div>
            <div class="feature-box"><h3>Global Scale</h3><p>Seamless connectivity.</p></div>
        </section>
        <footer>&copy; 2025 Shadow Enterprises Ltd. All Rights Reserved.</footer>
    </body>
    </html>
    """

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=1337, debug=False)