import os
from controller.usuario_controller import UsuarioController
from view.usuario_view import UsuarioView

def limpar_terminal():
    os.system('cls' if os.name == 'nt' else 'clear')

def main():
    view = UsuarioView()
    controller = UsuarioController(view)

    limpar_terminal()
    
    while True:
        view.mostrar_menu()
        opcao = input(" > Selecione uma opção: ").strip()

        if opcao == "1":
            controller.criar_usuario()
            # O feedback visual de sucesso
            view.mostrar_mensagem("SUCESSO: Usuário criado com sucesso!")
            input("\nPressione Enter para voltar ao menu...")
            limpar_terminal()

        elif opcao == "2":
            limpar_terminal()
            controller.listar_usuarios()
            input("\nPressione Enter para voltar ao menu...")
            limpar_terminal()

        elif opcao == "0":
            print("\nSaindo do sistema... Até logo!")
            break

        else:
            view.mostrar_mensagem("AVISO: Opção inválida!")
            input("\nPressione Enter para tentar novamente...")
            limpar_terminal()

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nOperação cancelada pelo usuário.")