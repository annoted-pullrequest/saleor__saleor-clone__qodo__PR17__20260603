from django.core.management.base import BaseCommand

from ...api import schema
from ...schema_printer import print_schema


class Command(BaseCommand):
    help = "Writes SDL for GraphQL API schema to stdout"

    def add_arguments(self, parser):
        parser.add_argument(
            "--preserve-order",
            action="store_true",
            dest="preserve_order",
            help="Keep SDL output in GraphQL type-map order.",
        )

    def handle(self, *args, **options):
        self.stdout.write(
            print_schema(schema, sort_schema=not options["preserve_order"])
        )
