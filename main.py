from controller.alertas import verificar_estoque, gerar_mensagem
from view.console import mostrar_mensagem
from service.email_service import enviar_email
from datetime import datetime

def horario_permitido():
    hora_atual = datetime.now().hour
    return True # teste para demonstração
    return hora_atual ==10 or hora_atual ==16  

def main():
    if not horario_permitido():
        print("⏰ Fora do horário permitido para envio de alertas.")
        return

    alertas = verificar_estoque()
    mensagem = gerar_mensagem(alertas)


    mostrar_mensagem(mensagem)


    if not alertas.empty:
        status = enviar_email(
            destinatario="elizavaldieroti@gmail.com",
            assunto="⚠️ Alerta de Estoque",
            mensagem=mensagem
        )

        if status == 202:
            print("📧 E-mail enviado com sucesso!")
        else:
            print("❌ Falha ao enviar o e-mail.")
    
if __name__ == "__main__":
    main()