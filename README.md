# 🚀 LEMP Stack na AWS com Python (Flask) + MySQL (RDS)

Este projeto demonstra o deploy completo de uma aplicação backend utilizando arquitetura real de produção na AWS.

## 🧠 Visão Geral

A aplicação consiste em uma API simples desenvolvida com Flask, exposta via Nginx e Gunicorn, e conectada a um banco de dados MySQL gerenciado pelo Amazon RDS.

---

## 🏗️ Arquitetura

```
Internet
   ↓
EC2 (Ubuntu)
   ↓
Nginx (Reverse Proxy)
   ↓
Gunicorn (WSGI Server)
   ↓
Flask (Aplicação Python)
   ↓
Amazon RDS (MySQL)
```

---

## ⚙️ Tecnologias Utilizadas

- 🐧 Linux (Ubuntu Server - EC2)
- 🌐 Nginx (Reverse Proxy)
- 🐍 Python + Flask
- ⚡ Gunicorn (Servidor WSGI)
- 🐬 MySQL
- ☁️ AWS EC2
- ☁️ AWS RDS

---

## 🚀 Funcionalidades

- API simples com Flask
- Endpoint `/mensagens` que consulta dados no banco
- Deploy completo em ambiente cloud
- Integração EC2 ↔ RDS com segurança via Security Groups

---

## 🔌 Endpoint

### GET /mensagens

Retorna mensagens armazenadas no banco de dados.

Exemplo de resposta:

```
ID: 1 | Texto: Olá da AWS 🚀
ID: 2 | Texto: EC2 + RDS funcionando!
```

---

## 🔧 Setup Local (WSL / Linux)

### 1. Clonar repositório

```
git clone https://github.com/seu-usuario/seu-repo.git
cd seu-repo
```

### 2. Criar ambiente virtual

```
python3 -m venv venv
source venv/bin/activate
```

### 3. Instalar dependências

```
pip install -r requirements.txt
```

### 4. Rodar aplicação

```
gunicorn -w 3 -b 127.0.0.1:8000 app:app
```

---

## ☁️ Deploy na AWS

### 1. EC2 (Servidor)

- Ubuntu Server 22.04
- Security Group:
  - Porta 22 → seu IP
  - Porta 80 → público

### 2. RDS (MySQL)

- Instância MySQL
- Public access: ❌ No
- Acesso permitido apenas pela EC2

### 3. Conexão EC2 → RDS

- Configuração via Security Group (porta 3306)

---

## 🔐 Variáveis de Ambiente

A aplicação utiliza variáveis de ambiente para conexão com o banco:

```
DB_HOST=
DB_USER=
DB_PASSWORD=
DB_NAME=
DB_PORT=3306
```

---

## ⚙️ Serviço (Systemd)

A aplicação roda como serviço no Linux:

```
/etc/systemd/system/app.service
```

Permite:
- execução contínua
- restart automático
- independência do terminal

---

## 🌐 Nginx

Configurado como reverse proxy:

```
http://localhost → Nginx → Gunicorn → Flask
```

---

## 🧠 Aprendizados

Este projeto cobre:

- Deploy de aplicação backend em cloud
- Configuração de servidor Linux
- Reverse proxy com Nginx
- Execução de aplicações Python em produção
- Integração segura entre serviços (EC2 + RDS)
- Uso de variáveis de ambiente e systemd

---

## 🚀 Próximos Passos

- 🌍 Domínio personalizado + HTTPS
- ⚙️ CI/CD com GitHub Actions
- 🐳 Containerização com Docker
- 📈 Escalabilidade com Load Balancer

---

## 📌 Autor

Desenvolvido por **Natan Santos**

---

## ⭐ Observação

Este projeto tem fins educacionais e demonstra a arquitetura base utilizada em aplicações reais em produção.
