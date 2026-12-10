
print("===== KIT DE SEGURANÇA v3.1 =====")

import subprocess
import ipaddress

servicos = {
    20: "FTP Data - transferência de dados",
    21: "FTP - transferência de arquivos. Risco: alto",
    22: "SSH - acesso remoto seguro",
    23: "Telnet - acesso remoto sem criptografia. Risco: alto",
    25: "SMTP - envio de e-mails",
    53: "DNS - resolução de nomes",
    80: "HTTP - servidor web",
    110: "POP3 - recebimento de e-mails",
    143: "IMAP - acesso a e-mails",
    443: "HTTPS - servidor web criptografado",
    445: "SMB - compartilhamento de arquivos",
    3306: "MySQL - banco de dados",
    3389: "RDP - acesso remoto Windows",
    5432: "PostgreSQL - banco de dados",
    8080: "HTTP alternativo - servidor web"
}


def consultar_porta(porta):

    if porta < 1 or porta > 65535:
        print("Porta inválida!")
        return

    resultado = servicos.get(porta)

    if resultado:
        print(f"Porta {porta}: {resultado}")
    else:
        print(f"Porta {porta}: serviço não catalogado.")


def escanear_nmap(ip):

    try:
        ipaddress.ip_address(ip)

        print(f"\nIniciando análise de {ip}...\n")

        resultado = subprocess.run(
            ["nmap", "-F", ip],
            capture_output=True,
            text=True,
            timeout=120
        )

        if resultado.returncode == 0:
            print(resultado.stdout)
        else:
            print("Erro durante a execução do Nmap:")
            print(resultado.stderr)

    except ValueError:
        print("Endereço IP inválido!")

    except FileNotFoundError:
        print("Nmap não encontrado. Verifique a instalação.")

    except subprocess.TimeoutExpired:
        print("A análise ultrapassou o tempo limite.")


continuar = "s"

while continuar == "s":

    print("\n===== MENU PRINCIPAL =====")
    print("1 - Consultar porta")
    print("2 - Escanear IP com Nmap")
    print("0 - Sair")

    opcao = input("\nEscolha uma opção: ")

    if opcao == "1":

        try:
            porta = int(input("Digite uma porta: "))
            consultar_porta(porta)

        except ValueError:
            print("Erro: digite um número inteiro.")

    elif opcao == "2":

        ip = input("Digite o IP para escanear: ")
        escanear_nmap(ip)

    elif opcao == "0":
        print("Encerrando o Kit de Segurança...")
        break

    else:
        print("Opção inválida!")

    continuar = input("\nDeseja continuar? (s/n): ").strip().lower()

print("\nPrograma finalizado.")
