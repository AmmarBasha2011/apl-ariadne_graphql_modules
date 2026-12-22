"""مولّد تلقائياً — مكتبة ariadne_graphql_modules لـ APL.

مكتبة ariadne_graphql_modules للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ariadne_graphql_modules، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ARIADNE_GRAPHQL_MODULES_FUNCS = {
    "مكتبة_اتحاد_نوع_اتحاد_نوع": "ariadne_graphql_modules.union_type.UnionType",
    "مكتبة_باسيس_أساس_نوع": "ariadne_graphql_modules.bases.BaseType",
    "مكتبة_باسيس_بيندابل_نوع": "ariadne_graphql_modules.bases.BindableType",
    "مكتبة_باسيس_ديفيريد_نوع": "ariadne_graphql_modules.bases.DeferredType",
    "مكتبة_باسيس_ديفينيتيون_نوع": "ariadne_graphql_modules.bases.DefinitionType",
    "مكتبة_ديبيندينسيس_جلب_ديبيندينسيس_فروم_اتحاد_نوع": "ariadne_graphql_modules.dependencies.get_dependencies_from_union_type",
    "مكتبة_ديبيندينسيس_جلب_ديبيندينسيس_فروم_ديريكتيفيس": "ariadne_graphql_modules.dependencies.get_dependencies_from_directives",
    "مكتبة_ديبيندينسيس_جلب_ديبيندينسيس_فروم_فيلدس": "ariadne_graphql_modules.dependencies.get_dependencies_from_fields",
    "مكتبة_ديبيندينسيس_جلب_ديبيندينسيس_فروم_وبجيكت_نوع": "ariadne_graphql_modules.dependencies.get_dependencies_from_object_type",
    "مكتبة_ديبيندينسيس_جلب_ديبيندينسيس_فروم_ينبوت_فيلدس": "ariadne_graphql_modules.dependencies.get_dependencies_from_input_fields",
    "مكتبة_ديبيندينسيس_جلب_ديبيندينسيس_فروم_ينبوت_نوع": "ariadne_graphql_modules.dependencies.get_dependencies_from_input_type",
    "مكتبة_ديبيندينسيس_جلب_ديبيندينسيس_فروم_ينتيرفاسيس": "ariadne_graphql_modules.dependencies.get_dependencies_from_interfaces",
    "مكتبة_ديريكتيف_نوع_ديريكتيف_نوع": "ariadne_graphql_modules.directive_type.DirectiveType",
    "مكتبة_ريسولفيرس_ميكسين_ريسولفيرس_ميكسين": "ariadne_graphql_modules.resolvers_mixin.ResolversMixin",
    "مكتبة_سكالار_نوع_سكالار_نوع": "ariadne_graphql_modules.scalar_type.ScalarType",
    "مكتبة_سوبسكريبتيون_نوع_سوبسكريبتيون_نوع": "ariadne_graphql_modules.subscription_type.SubscriptionType",
    "مكتبة_كوليكتيون_نوع_كوليكتيون_نوع": "ariadne_graphql_modules.collection_type.CollectionType",
    "مكتبة_موتاتيون_نوع_موتاتيون_نوع": "ariadne_graphql_modules.mutation_type.MutationType",
    "مكتبة_وبجيكت_نوع_وبجيكت_نوع": "ariadne_graphql_modules.object_type.ObjectType",
    "مكتبة_وتيلس_إنشاء_الياس_ريسولفير": "ariadne_graphql_modules.utils.create_alias_resolver",
    "مكتبة_وتيلس_بارس_ديفينيتيون": "ariadne_graphql_modules.utils.parse_definition",
    "مكتبة_وتيلس_ونوراب_نوع_نود": "ariadne_graphql_modules.utils.unwrap_type_node",
    "مكتبة_يكسيكوتابل_ستشيما_أضف_ديريكتيفيس_إلى_ستشيما": "ariadne_graphql_modules.executable_schema.add_directives_to_schema",
    "مكتبة_يكسيكوتابل_ستشيما_بارس_يكسترا_سدل": "ariadne_graphql_modules.executable_schema.parse_extra_sdl",
    "مكتبة_يكسيكوتابل_ستشيما_بويلد_روت_ستشيما": "ariadne_graphql_modules.executable_schema.build_root_schema",
    "مكتبة_يكسيكوتابل_ستشيما_بويلد_ستشيما": "ariadne_graphql_modules.executable_schema.build_schema",
    "مكتبة_يكسيكوتابل_ستشيما_جلب_كل_أنواع": "ariadne_graphql_modules.executable_schema.get_all_types",
    "مكتبة_يكسيكوتابل_ستشيما_ريبير_افتراضي_ينوم_قيم": "ariadne_graphql_modules.executable_schema.repair_default_enum_values",
    "مكتبة_يكسيكوتابل_ستشيما_فاليدات_نو_ميسينج_ديفينيتيونس": "ariadne_graphql_modules.executable_schema.validate_no_missing_definitions",
    "مكتبة_يكسيكوتابل_ستشيما_ماك_يكسيكوتابل_ستشيما": "ariadne_graphql_modules.executable_schema.make_executable_schema",
    "مكتبة_يكسيكوتابل_ستشيما_ميرج_روت_أنواع": "ariadne_graphql_modules.executable_schema.merge_root_types",
    "مكتبة_ينبوت_نوع_ينبوت_نوع": "ariadne_graphql_modules.input_type.InputType",
    "مكتبة_ينتيرفاك_نوع_ينتيرفاك_نوع": "ariadne_graphql_modules.interface_type.InterfaceType",
    "مكتبة_ينوم_نوع_ينوم_نوع": "ariadne_graphql_modules.enum_type.EnumType",
}

ARIADNE_GRAPHQL_MODULES_CONSTS = {
}

IMPORT_MODULES = ['ariadne_graphql_modules', 'ariadne_graphql_modules.bases', 'ariadne_graphql_modules.collection_type', 'ariadne_graphql_modules.convert_case', 'ariadne_graphql_modules.dependencies', 'ariadne_graphql_modules.directive_type', 'ariadne_graphql_modules.enum_type', 'ariadne_graphql_modules.executable_schema', 'ariadne_graphql_modules.input_type', 'ariadne_graphql_modules.interface_type', 'ariadne_graphql_modules.mutation_type', 'ariadne_graphql_modules.object_type', 'ariadne_graphql_modules.resolvers_mixin', 'ariadne_graphql_modules.scalar_type', 'ariadne_graphql_modules.subscription_type', 'ariadne_graphql_modules.union_type', 'ariadne_graphql_modules.utils']
IMPORT_CHECK = r"(?<![\w.])(?:ariadne_graphql_modules)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ARIADNE_GRAPHQL_MODULES_HELP = [
    "# ariadne_graphql_modules - مكتبة ariadne_graphql_modules للغة APL",
]

_ARIADNE_GRAPHQL_MODULES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ariadne_graphql_modules_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ARIADNE_GRAPHQL_MODULES_CONSTS:
        return ARIADNE_GRAPHQL_MODULES_CONSTS[word]
    if word in ARIADNE_GRAPHQL_MODULES_FUNCS:
        return ARIADNE_GRAPHQL_MODULES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ARIADNE_GRAPHQL_MODULES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ARIADNE_GRAPHQL_MODULES_TOKEN.sub(_ariadne_graphql_modules_replace, text)
