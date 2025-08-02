# 🔓 admin-finder

Ferramenta simples e eficaz de reconhecimento para localizar painéis administrativos em websites.  
Utiliza técnicas de **fuzzing básico** com um dicionário de caminhos comumente utilizados para acessos administrativos.

## ✨ Recursos
- Busca automática por diretórios administrativos.
- Compatível com diversos tipos de CMS e frameworks comuns.
- Pode ser facilmente expandido com novos caminhos.

## 🧠 Sobre a técnica
O reconhecimento de caminhos administrativos é parte do processo **OSINT** e de **Footprinting** em uma auditoria de segurança ou pentest. Ele permite identificar pontos sensíveis onde, caso haja falhas de autenticação, podem ocorrer **escalonamentos de privilégio**.

## 💻 Como usar

```bash
python3 admin_finder.py
```

E digite a URL desejada (ex: https://exemplo.com)

## 📌 Exemplo de uso:
```bash
Digite a URL do site alvo (ex: https://site.com): https://meusite.com
🔍 Iniciando varredura em: https://meusite.com

✅ Encontrado: https://meusite.com/admin
❌ https://meusite.com/cpanel - Código: 404
⚠️ Erro ao acessar https://meusite.com/admin3
```

## 📁 Futuras melhorias
- Integração com APIs de busca (e.g. Wayback Machine)
- Módulo de bypass de redirecionamento
- Modo Wordlist personalizado

## 🧠 Ethical Reminder
Essa ferramenta foi criada com fins educacionais e de testes autorizados.  
**Nunca utilize em sistemas que você não tem permissão legal para testar.**

---

![Hack Animation](https://media2.giphy.com/media/v1.Y2lkPTc5MGI3NjExcGc2NGV0YmhodHo5ZnZmNmhmN2VtczR4cW9hcHpscXZwdGluN3UwYyZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/UqxVRm1IaaIGk/giphy.gif)
