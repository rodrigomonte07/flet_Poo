import flet as ft

class Pessoa:
    def __init__(self, nome="", telefone="", email=""):
        self.nome = nome
        self.telefone = telefone
        self.email = email


class Cliente(Pessoa):
    def __init__(self, nome="", telefone="", email="", id_unico=""):
        super().__init__(nome, telefone, email)
        self.id_unico = id_unico


class Quarto:
    def __init__(self, numero, tipo, preco_diaria):
        self.numero = numero
        self.tipo = tipo
        self.preco_diaria = preco_diaria
        self.disponivel = True

    def __str__(self):
        status = "Disponível" if self.disponivel else "Ocupado"
        return f"Quarto {self.numero} ({self.tipo}) - R$ {self.preco_diaria:.2f} - {status}"


class Reserva:
    def __init__(self, cliente, quarto, checkin, checkout):
        self.cliente = cliente
        self.quarto = quarto
        self.checkin = checkin
        self.checkout = checkout
        self.status = "Ativa"

    def __str__(self):
        return (f"{self.cliente.nome} - Quarto {self.quarto.numero} | "
                f"Check-in: {self.checkin} | Check-out: {self.checkout} | Status: {self.status}")


class GerenciadorDeReservas:
    def __init__(self):
        self.clientes = []
        self.quartos = []
        self.reservas = []

    def encontrar_cliente(self, id_unico):
        return next((c for c in self.clientes if c.id_unico == id_unico), None)

    def encontrar_quarto(self, numero):
        return next((q for q in self.quartos if q.numero == numero), None)

    def verificar_disponiveis(self):
        return [q for q in self.quartos if q.disponivel]


def main(page: ft.Page):
    page.title = "Sistema de Reservas - Refúgio dos Sonhos"
    page.window_width = 500
    page.window_height = 700

    ger = GerenciadorDeReservas()

    
    numero_q = ft.TextField(label="Número do Quarto")
    tipo_q = ft.TextField(label="Tipo do Quarto")
    preco_q = ft.TextField(label="Preço da Diária")

    resultado = ft.Text("", size=16, color="green")

    
    id_cliente = ft.TextField(label="ID do Cliente")
    nome_cliente = ft.TextField(label="Nome")
    tel_cliente = ft.TextField(label="Telefone")
    email_cliente = ft.TextField(label="Email")

    num_quarto_res = ft.TextField(label="Número do Quarto")
    checkin_res = ft.TextField(label="Check-in")
    checkout_res = ft.TextField(label="Check-out")

    
    lista_view = ft.Column()

    
    def cadastrar_quarto(e):
        try:
            numero = int(numero_q.value)
            tipo = tipo_q.value
            preco = float(preco_q.value)

            quarto = Quarto(numero, tipo, preco)
            ger.quartos.append(quarto)

            resultado.value = "Quarto cadastrado com sucesso!"
            page.update()
        except:
            resultado.value = "Erro: Dados inválidos!"
            page.update()

    def criar_reserva(e):
        id_unico = id_cliente.value
        cliente = ger.encontrar_cliente(id_unico)

        
        if not cliente:
            cliente = Cliente(
                nome_cliente.value,
                tel_cliente.value,
                email_cliente.value,
                id_unico,
            )
            ger.clientes.append(cliente)

        quarto = ger.encontrar_quarto(int(num_quarto_res.value))

        if not quarto or not quarto.disponivel:
            resultado.value = "Quarto indisponível!"
            page.update()
            return

        reserva = Reserva(
            cliente,
            quarto,
            checkin_res.value,
            checkout_res.value
        )

        ger.reservas.append(reserva)
        quarto.disponivel = False

        resultado.value = "Reserva criada!"
        page.update()

    def listar_reservas(e):
        lista_view.controls.clear()

        if not ger.reservas:
            lista_view.controls.append(ft.Text("Nenhuma reserva encontrada."))
        else:
            for r in ger.reservas:
                lista_view.controls.append(ft.Text(str(r)))

        page.update()

    
    def home_view():
        return ft.Column(
            [
                ft.Text("Sistema de Reservas", size=22, weight="bold"),
                ft.ElevatedButton("Cadastrar Quarto", on_click=lambda e: page.go("/cad_quarto")),
                ft.ElevatedButton("Criar Reserva", on_click=lambda e: page.go("/criar_reserva")),
                ft.ElevatedButton("Listar Reservas", on_click=lambda e: page.go("/listar")),
            ]
        )

    def cad_quarto_view():
        return ft.Column(
            [
                ft.Text("Cadastrar Quarto", size=20, weight="bold"),
                numero_q,
                tipo_q,
                preco_q,
                ft.ElevatedButton("Salvar", on_click=cadastrar_quarto),
                resultado,
                ft.ElevatedButton("Voltar", on_click=lambda e: page.go("/")),
            ]
        )

    def criar_reserva_view():
        return ft.Column(
            [
                ft.Text("Criar Reserva", size=20, weight="bold"),
                id_cliente,
                nome_cliente,
                tel_cliente,
                email_cliente,
                num_quarto_res,
                checkin_res,
                checkout_res,
                ft.ElevatedButton("Salvar Reserva", on_click=criar_reserva),
                resultado,
                ft.ElevatedButton("Voltar", on_click=lambda e: page.go("/")),
            ]
        )

    def lista_view_page():
        return ft.Column(
            [
                ft.Text("Reservas", size=20, weight="bold"),
                lista_view,
                ft.ElevatedButton("Atualizar Lista", on_click=listar_reservas),
                ft.ElevatedButton("Voltar", on_click=lambda e: page.go("/")),
            ]
        )

    def route_change(route):
        page.views.clear()

        if page.route == "/":
            page.views.append(ft.View("/", [home_view()]))
        elif page.route == "/cad_quarto":
            page.views.append(ft.View("/cad_quarto", [cad_quarto_view()]))
        elif page.route == "/criar_reserva":
            page.views.append(ft.View("/criar_reserva", [criar_reserva_view()]))
        elif page.route == "/listar":
            page.views.append(ft.View("/listar", [lista_view_page()]))

        page.update()

    page.on_route_change = route_change
    page.go("/")


ft.app(main)