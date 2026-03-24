from decimal import Decimal

from django.core.management.base import BaseCommand

from apps.catalog.models import Category, Product


DEMO_CATEGORIES = [
    {
        "name": "Сухие смеси",
        "slug": "dry-mixes",
        "description": "Цемент, штукатурки, клеевые и выравнивающие составы для строительных и отделочных работ.",
    },
    {
        "name": "Кирпич и блоки",
        "slug": "bricks-and-blocks",
        "description": "Материалы для возведения стен, перегородок и несущих конструкций.",
    },
    {
        "name": "Инструменты",
        "slug": "tools",
        "description": "Электроинструмент и ручной инвентарь для монтажных и ремонтных работ.",
    },
    {
        "name": "Крепеж",
        "slug": "fasteners",
        "description": "Саморезы, анкеры, дюбели и сопутствующие элементы крепления.",
    },
    {
        "name": "Электрика",
        "slug": "electrical",
        "description": "Розетки, кабели, автоматы и аксессуары для электромонтажа.",
    },
    {
        "name": "Сантехника",
        "slug": "plumbing",
        "description": "Смесители, сифоны, трубы и комплектующие для водоснабжения.",
    },
    {
        "name": "Отделочные материалы",
        "slug": "finishing-materials",
        "description": "Плитка, панели, ламинат и материалы для чистовой отделки.",
    },
    {
        "name": "Лакокрасочные материалы",
        "slug": "paint-and-coatings",
        "description": "Грунтовки, краски, эмали и защитные покрытия.",
    },
]

DEMO_PRODUCTS = [
    {
        "category": "Сухие смеси",
        "name": "Цемент М500",
        "slug": "cement-m500",
        "short_description": "Высокопрочный портландцемент для бетонных и кладочных работ.",
        "description": "Портландцемент М500 подходит для приготовления бетона, растворов и фундаментных работ. Обладает высокой прочностью, устойчив к растрескиванию и равномерно схватывается.",
        "price": Decimal("490.00"),
        "stock_quantity": 120,
        "sku": "MIX-CEM-500",
        "brand": "ЕвроЦемент",
        "unit": "мешок",
    },
    {
        "category": "Инструменты",
        "name": "Перфоратор строительный",
        "slug": "construction-rotary-hammer",
        "short_description": "Профессиональный перфоратор для сверления и долбления бетона.",
        "description": "Модель с тремя режимами работы, антивибрационной рукояткой и быстросменным патроном SDS-plus. Подходит для интенсивных монтажных работ.",
        "price": Decimal("8790.00"),
        "stock_quantity": 14,
        "sku": "TOOL-PERF-001",
        "brand": "MakBuild",
        "unit": "шт",
    },
    {
        "category": "Крепеж",
        "name": "Саморезы по металлу",
        "slug": "metal-screws",
        "short_description": "Оцинкованные саморезы для тонколистового металла.",
        "description": "Саморезы с острым наконечником и антикоррозийным покрытием. Подходят для монтажа профилей, гипсокартонных систем и легких конструкций.",
        "price": Decimal("380.00"),
        "stock_quantity": 250,
        "sku": "FIX-SCR-MET",
        "brand": "FixPro",
        "unit": "упак",
    },
    {
        "category": "Отделочные материалы",
        "name": "Керамическая плитка",
        "slug": "ceramic-tile",
        "short_description": "Настенная плитка для кухни и ванной комнаты.",
        "description": "Износостойкая керамическая плитка с матовой поверхностью. Легко очищается, устойчива к влаге и бытовой химии.",
        "price": Decimal("1590.00"),
        "stock_quantity": 60,
        "sku": "FIN-TILE-204",
        "brand": "Ceramix",
        "unit": "м2",
    },
    {
        "category": "Электрика",
        "name": "Розетка двойная",
        "slug": "double-socket",
        "short_description": "Встраиваемая двойная розетка с заземлением.",
        "description": "Современная розетка для жилых и коммерческих помещений. Корпус выполнен из ударопрочного пластика, контакты защищены от перегрева.",
        "price": Decimal("420.00"),
        "stock_quantity": 95,
        "sku": "ELE-SOCK-02",
        "brand": "ElectroLine",
        "unit": "шт",
    },
    {
        "category": "Сантехника",
        "name": "Смеситель для кухни",
        "slug": "kitchen-faucet",
        "short_description": "Однорычажный смеситель с высоким изливом.",
        "description": "Хромированный кухонный смеситель с керамическим картриджем и плавным ходом рычага. Подходит для бытовых кухонь и небольших кафе.",
        "price": Decimal("4590.00"),
        "stock_quantity": 22,
        "sku": "SAN-MIX-KITCH",
        "brand": "AquaFlow",
        "unit": "шт",
    },
    {
        "category": "Лакокрасочные материалы",
        "name": "Грунтовка глубокого проникновения",
        "slug": "deep-penetration-primer",
        "short_description": "Укрепляющая грунтовка для внутренних и наружных работ.",
        "description": "Снижает впитываемость основания, повышает адгезию и уменьшает расход финишных материалов. Подходит для бетона, штукатурки и гипсокартона.",
        "price": Decimal("690.00"),
        "stock_quantity": 48,
        "sku": "PAINT-PRIMER-01",
        "brand": "ColorBase",
        "unit": "канистра",
    },
    {
        "category": "Сухие смеси",
        "name": "Шпаклевка финишная",
        "slug": "finish-putty",
        "short_description": "Финишная смесь для подготовки стен под покраску и обои.",
        "description": "Мелкодисперсная шпаклевка для тонкого выравнивания поверхностей. Обеспечивает гладкое основание под дальнейшую отделку.",
        "price": Decimal("560.00"),
        "stock_quantity": 80,
        "sku": "MIX-PUTTY-FIN",
        "brand": "KnaufStyle",
        "unit": "мешок",
    },
]


class Command(BaseCommand):
    help = "Populate the database with demo building materials data."

    def _build_unique_slug(self, model, base_slug: str, *, instance_pk=None) -> str:
        slug = base_slug
        counter = 2
        queryset = model.objects.all()
        if instance_pk is not None:
            queryset = queryset.exclude(pk=instance_pk)
        while queryset.filter(slug=slug).exists():
            slug = f"{base_slug}-{counter}"
            counter += 1
        return slug

    def handle(self, *args, **options):
        categories = {}
        for item in DEMO_CATEGORIES:
            existing_category = Category.objects.filter(name=item["name"]).first()
            slug = self._build_unique_slug(Category, item["slug"], instance_pk=getattr(existing_category, "pk", None))
            category, _ = Category.objects.update_or_create(
                name=item["name"],
                defaults={
                    "slug": slug,
                    "description": item["description"],
                    "is_active": True,
                },
            )
            categories[item["name"]] = category

        for item in DEMO_PRODUCTS:
            existing_product = Product.objects.filter(sku=item["sku"]).first()
            slug = self._build_unique_slug(Product, item["slug"], instance_pk=getattr(existing_product, "pk", None))
            Product.objects.update_or_create(
                sku=item["sku"],
                defaults={
                    "category": categories[item["category"]],
                    "name": item["name"],
                    "slug": slug,
                    "short_description": item["short_description"],
                    "description": item["description"],
                    "price": item["price"],
                    "stock_quantity": item["stock_quantity"],
                    "brand": item["brand"],
                    "unit": item["unit"],
                    "is_active": True,
                },
            )

        self.stdout.write(self.style.SUCCESS("Демо-данные успешно загружены."))
