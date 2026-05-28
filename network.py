# CLASS NETWORK TOOLKIT
# DEV NAME: SAULO YAMADE
# DATE: 20260527
# - CLASS: NetworkToolkit
# -- Methods Ping: 
#   --- ping_scan
#   --- ping_host
# -- Methods SSH: 
#   --- test_ssh_connection
#   --- check_file_exists_ssh
#   --- create_file_ssh
#   --- copy_file_ssh
#   --- delete_file_ssh

import paramiko, subprocess, platform, os

class NetworkToolkit:
    """Classe para centralizar ferramentas e testes de rede."""

    def __init__(self):
        # O construtor roda assim que o objeto é criado
        pass
    
    def ping_scan(self, ips: list, count: int = 4) -> list:
        """
        Verifica quais IPs de uma lista estão respondendo ao ping.

        :param ips: Lista de endereços IP ou domínios a serem verificados (ex: ['192.168.1.1', '192.168.1.2']).
        :return: Lista contendo apenas os IPs que responderam ao ping.
        """

        ips_ativos = []

        print(f"Iniciando varredura de ping em {len(ips)} equipamento(s)...")

        for ip in ips:
            if self.ping_host(ip, count=count):
                ips_ativos.append(ip)

        print(f"\nVarredura concluída! {len(ips_ativos)} de {len(ips)} equipamento(s) responderam.")
        return ips_ativos
    
    def ping_host(self, ip: str, count: int = 4, timeout: int = 2) -> bool:
        """
        Dispara pacotes de PING para um equipamento para verificar se está ativo.
        
        :param ip: O endereço IP ou domínio do equipamento (ex: '192.168.1.1').
        :param count: O número de vezes que deseja enviar o ping.
        :param timeout: Tempo limite em segundos para esperar por resposta de cada pacote.
        :return: True se o equipamento respondeu, False caso contrário.
        """
        # Identifica o sistema operacional para ajustar os parâmetros do comando
        # Windows usa '-n' e '-w' (milissegundos). Linux/Mac usa '-c' e '-W' (segundos).
        is_windows = platform.system().lower() == "windows"
        
        param_count = "-n" if is_windows else "-c"
        param_timeout = "-w" if is_windows else "-W"
        timeout_value = str(timeout * 1000) if is_windows else str(timeout)

        # Monta o comando de terminal
        comando = [
            "ping", 
            param_count, str(count), 
            param_timeout, timeout_value, 
            ip
        ]
        
        try:
            print(f"Pingando {ip} ({count} vezes)...")
            
            # Executa o comando escondendo a saída padrão do terminal (stdout/stderr)
            # para não poluir a tela com o texto bruto do ping
            resultado = subprocess.run(
                comando, 
                stdout=subprocess.DEVNULL, 
                stderr=subprocess.DEVNULL
            )
            
            # O código de retorno (returncode) 0 significa sucesso absoluto (host ativo)
            if resultado.returncode == 0:
                print(f"Equipamento {ip} está ATIVO!")
                return True
            else:
                print(f"Equipamento {ip} está INATIVO (Sem resposta).")
                return False
                
        except Exception as e:
            print(f"Erro ao tentar executar o comando ping: {e}")
            return False
    
    def test_ssh_connection(self, ip: str, user: str, password: str, port: int = 22, timeout: int = 5) -> bool:
        """
        Testa o ping antes de executar a conexão SSH
        Testa se uma máquina permite a conexão SSH com as credenciais fornecidas.
        Retorna True se conectar com sucesso, ou False caso falhe.
        """

        # Verifica ping
        if not self.ping_host(ip, count=2, timeout=timeout):
            print(f"Abortando SSH: O equipamento {ip} não respondeu ao ping básico.")
            return False

        print(f"Host {ip} respondeu ao ping! Prosseguindo para a tentativa de SSH...")

        # Cria o cliente SSH do Paramiko
        ssh = paramiko.SSHClient()
        
        # Linha crucial: Ignora a validação de chave SSH ausente no arquivo 'known_hosts' local
        ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())        
        
        try:
            print(f"Tentando conectar em {ip}:{port} via SSH...")
            
            # Tenta realizar o handshake e login
            ssh.connect(
                hostname=ip, 
                port=port, 
                username=user, 
                password=password, 
                timeout=timeout,
            )
            
            # Se chegou aqui, deu certo! Fecha a conexão e retorna True
            ssh.close()
            print(f"Conexão SSH estabelecida com sucesso em {ip}!")
            return True
            
        except paramiko.AuthenticationException:
            print(f"Falha de Autenticação: Usuário ou senha incorretos para {ip}.")
            return False
        except paramiko.SSHException as ssh_err:
            print(f"Erro de protocolo SSH ao conectar em {ip}: {ssh_err}")
            return False
        except Exception as e:
            print(f"Falha de Rede: Não foi possível alcançar o IP {ip}. Detalhe: {e}")
            return False
    
    def check_file_exists_ssh(self, ip: str, user: str, password: str, filepath: str, port: int = 22, timeout: int = 5) -> bool:
        """
        Verifica se um arquivo existe em um equipamento remoto via SSH.

        :param ip: O endereço IP ou domínio do equipamento.
        :param user: O usuário SSH.
        :param password: A senha SSH.
        :param filepath: O caminho completo do arquivo remoto (ex: '/etc/hosts').
        :param port: A porta SSH (padrão: 22).
        :param timeout: Tempo limite em segundos.
        :return: True se o arquivo existir, False caso contrário.
        """

        # Valida ping + SSH antes de prosseguir, reutilizando o método já existente
        if not self.test_ssh_connection(ip, user, password, port, timeout):
            print(f"Abortando: Não foi possível estabelecer conexão SSH com {ip}.")
            return False

        ssh = paramiko.SSHClient()
        ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
        ssh.connect(hostname=ip, port=port, username=user, password=password, timeout=timeout)

        stdin, stdout, stderr = ssh.exec_command(f"test -f '{filepath}' && echo EXISTS || echo NOT_FOUND")
        output = stdout.read().decode().strip()

        ssh.close()

        if output == "EXISTS":
            print(f"Arquivo '{filepath}' ENCONTRADO em {ip}.")
            return True
        else:
            print(f"Arquivo '{filepath}' NÃO encontrado em {ip}.")
            return False
        
    def create_file_ssh(self, ip: str, user: str, password: str, filepath: str, content: str = "", port: int = 22, timeout: int = 5) -> bool:
        """
        Cria um arquivo em um equipamento remoto via SSH.

        :param ip: O endereço IP ou domínio do equipamento.
        :param user: O usuário SSH.
        :param password: A senha SSH.
        :param filepath: O caminho completo onde o arquivo será criado (ex: '/tmp/teste.txt').
        :param content: O conteúdo a ser escrito no arquivo (padrão: arquivo vazio).
        :param port: A porta SSH (padrão: 22).
        :param timeout: Tempo limite em segundos.
        :return: True se o arquivo foi criado com sucesso, False caso contrário.
        """

        if not self.ping_host(ip, count=2, timeout=timeout):
            print(f"Abortando: O equipamento {ip} não respondeu ao ping.")
            return False

        ssh = paramiko.SSHClient()
        ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())

        try:
            print(f"Conectando em {ip} para criar o arquivo: {filepath}")
            ssh.connect(hostname=ip, port=port, username=user, password=password, timeout=timeout)

            # Usa o SFTP para transferir o conteúdo diretamente como arquivo
            # É mais seguro que montar o conteúdo dentro de um comando shell
            sftp = ssh.open_sftp()

            with sftp.open(filepath, 'w') as remote_file:
                remote_file.write(content)

            sftp.close()
            ssh.close()

            print(f"Arquivo '{filepath}' criado com sucesso em {ip}!")
            return True

        except PermissionError:
            print(f"Sem permissão para criar o arquivo '{filepath}' em {ip}.")
            return False
        except paramiko.AuthenticationException:
            print(f"Falha de Autenticação: Usuário ou senha incorretos para {ip}.")
            return False
        except paramiko.SSHException as ssh_err:
            print(f"Erro de protocolo SSH ao conectar em {ip}: {ssh_err}")
            return False
        except Exception as e:
            print(f"Erro ao criar o arquivo em {ip}. Detalhe: {e}")
            return False
        
    def copy_file_ssh(self, ip: str, user: str, password: str, local_filepath: str, remote_filepath: str, port: int = 22, timeout: int = 5) -> bool:
        """
        Copia um arquivo local para um equipamento remoto via SSH.

        :param ip: O endereço IP ou domínio do equipamento.
        :param user: O usuário SSH.
        :param password: A senha SSH.
        :param local_filepath: O caminho completo do arquivo local (ex: '/home/user/arquivo.txt').
        :param remote_filepath: O caminho completo de destino no servidor (ex: '/tmp/arquivo.txt').
        :param port: A porta SSH (padrão: 22).
        :param timeout: Tempo limite em segundos.
        :return: True se o arquivo foi copiado com sucesso, False caso contrário.
        """

        # Valida se o arquivo local realmente existe antes de tentar copiar
        if not os.path.isfile(local_filepath):
            print(f"Abortando: O arquivo local '{local_filepath}' não encontrado.")
            return False

        if not self.test_ssh_connection(ip, user, password, port, timeout):
            print(f"Abortando: Não foi possível estabelecer conexão SSH com {ip}.")
            return False

        ssh = paramiko.SSHClient()
        ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
        ssh.connect(hostname=ip, port=port, username=user, password=password, timeout=timeout)

        try:
            sftp = ssh.open_sftp()
            sftp.put(local_filepath, remote_filepath)
            sftp.close()
            ssh.close()

            print(f"Arquivo '{local_filepath}' copiado com sucesso para '{ip}:{remote_filepath}'!")
            return True

        except PermissionError:
            print(f"Sem permissão para copiar para '{remote_filepath}' em {ip}.")
            return False
        except Exception as e:
            print(f"Erro ao copiar o arquivo para {ip}. Detalhe: {e}")
            return False
        
    def delete_file_ssh(self, ip: str, user: str, password: str, filepath: str, port: int = 22, timeout: int = 5) -> bool:
        """
        Exclui um arquivo em um equipamento remoto via SSH.

        :param ip: O endereço IP ou domínio do equipamento.
        :param user: O usuário SSH.
        :param password: A senha SSH.
        :param filepath: O caminho completo do arquivo a ser excluído (ex: '/tmp/teste.txt').
        :param port: A porta SSH (padrão: 22).
        :param timeout: Tempo limite em segundos.
        :return: True se o arquivo foi excluído com sucesso, False caso contrário.
        """

        if not self.test_ssh_connection(ip, user, password, port, timeout):
            print(f"Abortando: Não foi possível estabelecer conexão SSH com {ip}.")
            return False

        # Antes de tentar excluir, verifica se o arquivo realmente existe
        if not self.check_file_exists_ssh(ip, user, password, filepath, port, timeout):
            print(f"Abortando: O arquivo '{filepath}' não existe em {ip}.")
            return False

        ssh = paramiko.SSHClient()
        ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
        ssh.connect(hostname=ip, port=port, username=user, password=password, timeout=timeout)

        try:
            sftp = ssh.open_sftp()
            sftp.remove(filepath)
            sftp.close()
            ssh.close()

            print(f"Arquivo '{filepath}' excluído com sucesso em {ip}!")
            return True

        except PermissionError:
            print(f"Sem permissão para excluir o arquivo '{filepath}' em {ip}.")
            return False
        except Exception as e:
            print(f"Erro ao excluir o arquivo em {ip}. Detalhe: {e}")
            return False