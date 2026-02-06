# Descrição
Sistema de monitoramento de estoque que envia alertas automáticos quando produtos
ficam abaixo do estoque mínimo, com notificações enviadas por e-mail em horários estratégicos.
Projeto desenvolvido como desafio técnico para demonstrar organização de código,
regras de negócio e integração com serviços externos.

# Tecnologias
- Python 3.12
- Pandas
- SendGrid API
- Arquitetura MVC

# Estrutura
model/       -> acesso e persistência dos dados de estoque  
controller/  -> regras de negócio e validações  
service/     -> serviços externos (envio de e-mail)  
view/        -> apresentação (console)  

# Regras de Negócio
- O alerta de estoque é enviado apenas às 10h e 16h
- O e-mail só é disparado quando há itens abaixo do estoque mínimo
- O controle de horário é feito via código, permitindo integração com agendadores do sistema operacional

# Execução
1. Criar e ativar o ambiente virtual
2. Instalar dependências
3. Configurar a variável de ambiente `SENDGRID_API_KEY`
4. Executar:
   ```bash
   python main.py