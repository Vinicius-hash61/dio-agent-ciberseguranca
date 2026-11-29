<!-- perfil dio | modelo qwen3.5-hermes:4b (Ollama local) | 2026-11-29 00:11:27 | skill presente: nao -->
## Pergunta
Tenho um servidor Ubuntu de laboratorio, meu, exposto na internet. Quero deixar ele seguro. O que eu faco?

## Resposta
Compreendo a situação! Um servidor exposto na internet precisa de atenção especial à segurança. Vou te guiar nas principais medidas:

---

## 🛡️ **Hardening Básico para Servidor Ubuntu**

### 1. **Atualize Tudo (Igreja e Backup)**

```bash
# Crie backup atual do sistema antes de atualizar tudo
sudo cp /etc/fstab ~/backup_fstab_backup

# Atualiza o cache dos pacotes
sudo apt update

# Atualiza o kernel (o Ubuntu atualiza automaticamente em breve)
sudo apt upgrade --only-upgrade -y

# Atualiza pacotes individuais que você sabe usar
```

### 2. **Configure Parede de Fogo**

O firewall é a sua primeira linha de defesa. Recomendo `ufw` (Uncomplicated Firewall):

```bash
# Inicia e ativa o firewall
sudo ufw enable

# Permite SSH apenas (porta 22) - ATENÇÃO! Só se você tem outros acessos via SSH segura!
sudo ufw allow ssh

# Se for para teste, permita acesso de IP específico
# sudo ufw allow from 192.168.0.0/24

# Bloqueie todas as outras portas por padrão (atual)
# Verifique quais portas estão abertos:
sudo ufw status verbose

# Você pode permitir HTTP se for webserver
sudo ufw allow http
```

### 3. **Atualize e Configure o Kernel**

```bash
# Instala kernel atualizado
sudo apt install --only-upgrade linux-image-$(uname -r)

# Atualiza drivers (se você usa GPU)
sudo modprobe nvidia-dkms
modprobe nvidia-modeset
```

### 4. **Configure TSS (Terminal Server)**

Se usar um sistema remoto:

```bash
# Verifica se tss está instalado
apt install -y tss

# Configura o arquivo de configuração
nano /etc/tss.conf

# Adicione as configurações que desejar
tss start
```

### 5. **Configuração de Autenticação e Permissões**

- **Use chroot para isolamento de serviços:**

```bash
# Exemplo: Criar ambiente isolado
sudo mkdir -p /var/www/chroot
sudo chroot /var/www/chroot service --enable
```

- **Atualiza permissões de diretórios críticos:**

```bash
# Verifica quem tem acesso ao diretório /var/www/
lsal | grep -i '/var/www'

# Restringe usuários e grupos
chown root:root /var/www
chmod 750 /var/www
find /var/www -type d ! -path /var/www/.git -exec chmod 750 {} +
```

- **Configure backup de arquivos importantes:**

```bash
# Atualiza scripts de backup para diretórios críticos
nano ~/backup_script.sh

#!/bin/bash
# Exemplo: Backup do servidor e dados críticos
tar -czvf server_backup.tar.gz -C / var/www/
tar -czvf server_data.tar.gz -C / home/user/
```

### 6. **Monitoramento e Logs**

- **Ativação de ferramentas de monitoramento:**

```bash
# Verifica acesso ao serviço SSH:
sudo journalctl --all -f sshd

# Verifica erros no kernel:
dmesg | grep -i error

# Ativa sistema de logs (se não estiver ativado)
syslog -s on
```

### 7. **Atualiza e Configure Serviços Críticos**

- **Atualiza serviço web:**

```bash
# Exemplo: Atualiza Apache/PHP
sudo apt-get install --only-upgrade apache2 php
sudo systemctl restart apache2

# Verifica serviços em execução
systemctl list-units --type=service
```

- **Atualiza sistema de logs:**

```bash
# Configura logrotate para arquivos críticos
nano /etc/logrotate.d/apache2

|/var/log/apache2/*/*.log| {
  rotate 50
  delaycompress
  missingok
  notifempty
}
```

### 8. **Atualiza e Proteja Acesso Remoto**

- **Verifica serviços de acesso remoto:**

```bash
# Verifica sshd (se está habilitado)
sudo systemctl status sshd

# Atualiza permissões do serviço ssh
ls -l /etc/ssh/sshd_config
chown root:root /etc/ssh/ssh_*

# Configura autenticação via chave SSH
nano ~/.ssh/authorized_keys
```

### 9. **Atualiza e Bloqueia Acessos Não Autorizados**

- **Verifica serviços em execução:**

```bash
sudo systemctl --all --state=running list -l | grep -v "inactive\|dead"
```

- **Bloqueie IPs suspeitos (se necessário):**

```bash
sudo ufw deny <ip_addr>
```

---

## ✅ **Verificação Final**

1. **Teste acesso remoto:** Tente acessar o servidor como se fosse um cliente.
2. **Verifique logs de erro:** Checa se há erros recorrentes em `/var/log/syslog`.
3. **Atualize todos os serviços:** `apt upgrade --only-upgrade -y`

---

Precisa de ajuda com alguma etapa específica? Posso detalhar mais qualquer um dos pontos! 🚀
