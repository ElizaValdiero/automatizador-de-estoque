import os
from sendgrid import SendGridAPIClient
from sendgrid.helpers.mail import Mail


def enviar_email(destinatario, assunto, mensagem):

    api_key = os.environ.get("SENDGRID_API_KEY")

    if not api_key:
        raise Exception("SENDGRID_API_KEY não configurada")

    html_content = f"""
    <h2 style="color:red;">⚠️ Alerta de Estoque</h2>
    <p>{mensagem.replace("\n", "<br>")}</p>
    """

    email = Mail(
        from_email="elizavaldiero@gmail.com",
        to_emails=destinatario,
        subject=assunto,
        html_content=html_content
    )

    try:
        sg = SendGridAPIClient(api_key)
        response = sg.send(email)
        return response.status_code
    except Exception as e:
        print("Erro ao enviar e-mail:", e)
        return None
