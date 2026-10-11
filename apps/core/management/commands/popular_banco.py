import random
from datetime import timedelta

from django.core.management.base import BaseCommand
from django.db import transaction
from django.db.models import Q
from django.utils import timezone
from django.utils.text import slugify

from apps.organization.models import Event, Organization
from apps.user.models import User
from apps.volunteer.models import Subscription, Volunteer

SENHA_PADRAO = "senha123"
DOMINIO_EXEMPLO = "@exemplo.com"

NOMES = [
    "Ana", "Bruno", "Carla", "Diego", "Eduarda", "Felipe", "Gabriela", "Henrique",
    "Isabela", "João", "Karina", "Lucas", "Mariana", "Nicolas", "Olívia", "Pedro",
    "Rafaela", "Samuel", "Tatiane", "Vinícius",
]
SOBRENOMES = [
    "Silva", "Souza", "Oliveira", "Santos", "Pereira", "Lima", "Costa", "Ferreira",
    "Almeida", "Rodrigues", "Nascimento", "Carvalho", "Gomes", "Martins", "Ribeiro",
]

ONGS = [
    "Mãos Solidárias",
    "Instituto Verde Vida",
    "Amigos dos Animais",
    "Projeto Alfabetizar",
    "Cozinha Comunitária",
    "Rede Cuidar",
]

# (título, local, vagas, duração em horas)
EVENTOS = [
    ("Mutirão de limpeza da praia", "Av. Beira Mar, 1000 - Praia Central", 30, 4),
    ("Distribuição de marmitas", "Praça da Sé, s/n - Centro", 15, 3),
    ("Feira de adoção de pets", "Parque Municipal - Portão 2", 20, 6),
    ("Reforço escolar de matemática", "Escola Estadual Dom Pedro II", 10, 2),
    ("Plantio de mudas nativas", "Reserva Ecológica do Rio Verde", 40, 5),
    ("Arrecadação de agasalhos", "Terminal Rodoviário - Hall principal", 12, 4),
    ("Oficina de leitura para crianças", "Biblioteca Pública Municipal", 8, 2),
    ("Campanha de doação de sangue", "Hemocentro Regional", 25, 3),
    ("Visita ao lar de idosos", "Lar São Vicente de Paulo", 12, 3),
    ("Reforma da horta comunitária", "Rua das Flores, 45 - Jardim Esperança", 18, 6),
]


def _digito_verificador(numeros, pesos):
    resto = sum(n * p for n, p in zip(numeros, pesos)) % 11
    return 0 if resto < 2 else 11 - resto


def gerar_cpf():
    base = [random.randint(0, 9) for _ in range(9)]
    d1 = _digito_verificador(base, range(10, 1, -1))
    d2 = _digito_verificador(base + [d1], range(11, 1, -1))
    n = "".join(map(str, base + [d1, d2]))
    return f"{n[:3]}.{n[3:6]}.{n[6:9]}-{n[9:]}"


def gerar_cnpj():
    base = [random.randint(0, 9) for _ in range(8)] + [0, 0, 0, 1]
    pesos = [5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2]
    d1 = _digito_verificador(base, pesos)
    d2 = _digito_verificador(base + [d1], [6] + pesos)
    n = "".join(map(str, base + [d1, d2]))
    return f"{n[:2]}.{n[2:5]}.{n[5:8]}/{n[8:12]}-{n[12:]}"


class Command(BaseCommand):
    help = "Popula o banco com voluntários, ONGs, eventos e inscrições de exemplo."

    def add_arguments(self, parser):
        parser.add_argument(
            "--voluntarios",
            type=int,
            default=20,
            help="Quantidade de voluntários a criar (padrão: 20)",
        )
        parser.add_argument(
            "--limpar",
            action="store_true",
            help=f"Remove os dados de exemplo (usuários {DOMINIO_EXEMPLO}) antes de popular",
        )

    @transaction.atomic
    def handle(self, *args, **options):
        random.seed(42)

        if options["limpar"]:
            self._limpar()

        voluntarios = self._criar_voluntarios(options["voluntarios"])
        ongs = self._criar_ongs()
        eventos = self._criar_eventos(ongs)
        self._criar_inscricoes(eventos, voluntarios)

        self.stdout.write(self.style.SUCCESS("\nBanco populado com sucesso!"))
        self.stdout.write(f"Senha de todos os usuários de exemplo: {SENHA_PADRAO}")

    def _limpar(self):
        eventos = Event.objects.filter(
            organizers__user__email__endswith=DOMINIO_EXEMPLO
        )
        # As inscrições protegem eventos e voluntários contra exclusão.
        Subscription.objects.filter(
            Q(event__in=eventos)
            | Q(volunteer__user__email__endswith=DOMINIO_EXEMPLO)
        ).delete()
        eventos.delete()
        apagados, _ = User.objects.filter(email__endswith=DOMINIO_EXEMPLO).delete()
        self.stdout.write(
            self.style.WARNING(f"Dados de exemplo removidos ({apagados} registros).")
        )

    def _criar_usuario(self, nome, username):
        partes = nome.split()
        user, criado = User.objects.get_or_create(
            email=f"{username}{DOMINIO_EXEMPLO}",
            defaults={
                "username": username,
                "name": nome,
                "first_name": partes[0],
                "last_name": " ".join(partes[1:]),
            },
        )
        if criado:
            user.set_password(SENHA_PADRAO)
            user.save(update_fields=["password"])
        return user

    def _criar_voluntarios(self, quantidade):
        voluntarios = []
        criados = 0
        for i in range(quantidade):
            nome = f"{NOMES[i % len(NOMES)]} {SOBRENOMES[i % len(SOBRENOMES)]}"
            user = self._criar_usuario(nome, f"voluntario{i + 1}")
            if not hasattr(user, "volunteer"):
                cpf = gerar_cpf()
                while Volunteer.objects.filter(cpf=cpf).exists():
                    cpf = gerar_cpf()
                Volunteer.objects.create(user=user, cpf=cpf)
                criados += 1
            voluntarios.append(user.volunteer)
        self.stdout.write(f"Voluntários: {criados} criados, {len(voluntarios)} no total")
        return voluntarios

    def _criar_ongs(self):
        ongs = []
        criados = 0
        for i, nome in enumerate(ONGS):
            user = self._criar_usuario(nome, f"ong{i + 1}")
            if not hasattr(user, "organization"):
                cnpj = gerar_cnpj()
                while Organization.objects.filter(cnpj=cnpj).exists():
                    cnpj = gerar_cnpj()
                Organization.objects.create(user=user, cnpj=cnpj)
                criados += 1
            ongs.append(user.organization)
        self.stdout.write(f"ONGs: {criados} criadas, {len(ongs)} no total")
        return ongs

    def _criar_eventos(self, ongs):
        eventos = []
        criados = 0
        agora = timezone.now()
        for i, (titulo, local, vagas, duracao) in enumerate(EVENTOS):
            evento, criado = Event.objects.get_or_create(
                slug=slugify(titulo),
                defaults={
                    "title": titulo,
                    "local": local,
                    "spots": vagas,
                    "duration": duracao,
                    "event_date": agora + timedelta(days=7 + i * 5, hours=9),
                    "description": (
                        f"Venha participar do evento {titulo}. Atividade voluntária "
                        f"com duração aproximada de {duracao}h. Traga água e protetor solar."
                    ),
                },
            )
            if criado:
                evento.organizers.add(ongs[i % len(ongs)])
                if i % 3 == 0:  # alguns eventos têm mais de um organizador
                    evento.organizers.add(ongs[(i + 1) % len(ongs)])
                criados += 1
            eventos.append(evento)
        self.stdout.write(f"Eventos: {criados} criados, {len(eventos)} no total")
        return eventos

    def _criar_inscricoes(self, eventos, voluntarios):
        criadas = 0
        for evento in eventos:
            if evento.subscriptions.exists():
                continue  # evento já populado numa execução anterior
            # ocupa entre 30% e 100% das vagas, limitado ao número de voluntários
            quantidade = min(
                random.randint(max(1, int(evento.spots * 0.3)), evento.spots),
                len(voluntarios),
            )
            for voluntario in random.sample(voluntarios, quantidade):
                _, criada = Subscription.objects.get_or_create(
                    event=evento, volunteer=voluntario
                )
                criadas += int(criada)
        self.stdout.write(f"Inscrições: {criadas} criadas")
