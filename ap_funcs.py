"""مولّد تلقائياً — مكتبة ap لـ APL.

مكتبة ap للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ap، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AP_FUNCS = {
    "مكتبة_كلي_ستودي_كوماند": "ap.cli.study_command",
    "مكتبة_كلي_كوماندس_جينيرات_طبّق_إنشاء_كونسيبت_طبّق_برومبت": "ap.cli_commands.generate_map.create_concept_map_prompt",
    "مكتبة_كلي_كوماندس_جينيرات_طبّق_جينيرات_طبّق": "ap.cli_commands.generate_map.generate_map",
    "مكتبة_كلي_كوماندس_جينيرات_كويز_إنشاء_كويز_برومبت": "ap.cli_commands.generate_quiz.create_quiz_prompt",
    "مكتبة_كلي_كوماندس_جينيرات_كويز_باراليل_كويز_جينيراتور": "ap.cli_commands.generate_quiz.ParallelQuizGenerator",
    "مكتبة_كلي_كوماندس_جينيرات_كويز_باراليل_كويز_جينيراتور_إنشاء_مقطع_برومبت": "ap.cli_commands.generate_quiz.ParallelQuizGenerator.create_chunk_prompt",
    "مكتبة_كلي_كوماندس_جينيرات_كويز_باراليل_كويز_جينيراتور_احذف_دوبليكات_كويستيونس": "ap.cli_commands.generate_quiz.ParallelQuizGenerator.remove_duplicate_questions",
    "مكتبة_كلي_كوماندس_جينيرات_كويز_باراليل_كويز_جينيراتور_جينيرات_باراليل_كويز": "ap.cli_commands.generate_quiz.ParallelQuizGenerator.generate_parallel_quiz",
    "مكتبة_كلي_كوماندس_جينيرات_كويز_باراليل_كويز_جينيراتور_جينيرات_مقطع_كويستيونس": "ap.cli_commands.generate_quiz.ParallelQuizGenerator.generate_chunk_questions",
    "مكتبة_كلي_كوماندس_جينيرات_كويز_باراليل_كويز_جينيراتور_كالكولات_سيميلاريتي": "ap.cli_commands.generate_quiz.ParallelQuizGenerator.calculate_similarity",
    "مكتبة_كلي_كوماندس_جينيرات_كويز_باراليل_كويز_جينيراتور_ميرج_اند_وبتيميز_ريسولتس": "ap.cli_commands.generate_quiz.ParallelQuizGenerator.merge_and_optimize_results",
    "مكتبة_كلي_كوماندس_جينيرات_كويز_باراليل_كويز_جينيراتور_يكستراكت_كيوردس": "ap.cli_commands.generate_quiz.ParallelQuizGenerator.extract_keywords",
    "مكتبة_كلي_كوماندس_جينيرات_كويز_جينيرات_كويز": "ap.cli_commands.generate_quiz.generate_quiz",
    "مكتبة_كلي_كوماندس_جينيرات_كويز_جينيرات_كويز_ينتيرنال": "ap.cli_commands.generate_quiz.generate_quiz_internal",
    "مكتبة_كلي_كوماندس_جينيرات_كويز_جينيراتيون_نتيجة": "ap.cli_commands.generate_quiz.GenerationResult",
    "مكتبة_كلي_كوماندس_جينيرات_كويز_كونتينت_مقطع": "ap.cli_commands.generate_quiz.ContentChunk",
    "مكتبة_كلي_كوماندس_ديسبلي_تري_جلب_ستاتوس_يكون_فروم_كونسيبت": "ap.cli_commands.display_tree.get_status_icon_from_concept",
    "مكتبة_كلي_كوماندس_ديسبلي_تري_ديسبلي_تري": "ap.cli_commands.display_tree.display_tree",
    "مكتبة_كلي_كوماندس_ديسبلي_تري_ديسبلي_توبيك_ديتيلس": "ap.cli_commands.display_tree.display_topic_details",
    "مكتبة_كلي_كوماندس_ديسبلي_تري_ديسبلي_جلوبال_وفيرفيو": "ap.cli_commands.display_tree.display_global_overview",
    "مكتبة_كلي_كوماندس_ديسبلي_تري_سوجيست_افيلابل_توبيكس": "ap.cli_commands.display_tree.suggest_available_topics",
    "مكتبة_كلي_كوماندس_ستودي_ستودي": "ap.cli_commands.study.study",
    "مكتبة_كلي_كوماندس_ستودي_ستودي_حالة": "ap.cli_commands.study.StudyState",
    "مكتبة_كلي_كوماندس_ستودي_ستودي_حالة_جلب_بروجريس_سوماري": "ap.cli_commands.study.StudyState.get_progress_summary",
    "مكتبة_كلي_كوماندس_ستودي_ستودي_حالة_ساف_حالة": "ap.cli_commands.study.StudyState.save_state",
    "مكتبة_كلي_كوماندس_ستودي_ستودي_حالة_كلينوب": "ap.cli_commands.study.StudyState.cleanup",
    "مكتبة_كلي_كوماندس_ستودي_ستودي_حالة_مارك_ستيب_كومبليتيد": "ap.cli_commands.study.StudyState.mark_step_completed",
    "مكتبة_كلي_كوماندس_ستودي_ستودي_حالة_هل_ستيب_كومبليتيد": "ap.cli_commands.study.StudyState.is_step_completed",
    "مكتبة_كلي_كوماندس_ستودي_شو_بروجريس_بار": "ap.cli_commands.study.show_progress_bar",
    "مكتبة_كلي_كوماندس_ستودي_شو_ستيب_ستاتوس": "ap.cli_commands.study.show_step_status",
    "مكتبة_كلي_كوماندس_كويز_كويز": "ap.cli_commands.quiz.quiz",
    "مكتبة_كلي_كوماندس_يكسبلين_إنشاء_يكسبلاناتيون_برومبت": "ap.cli_commands.explain.create_explanation_prompt",
    "مكتبة_كلي_كوماندس_يكسبلين_اناليز_دوكومينت_ستروكتور": "ap.cli_commands.explain.analyze_document_structure",
    "مكتبة_كلي_كوماندس_يكسبلين_يكسبلين": "ap.cli_commands.explain.explain",
    "مكتبة_كلي_كوماندس_ينيت_إعداد_ينيت_إعداد": "ap.cli_commands.init_config.init_config",
    "مكتبة_كلي_مين": "ap.cli.main",
    "مكتبة_كور_كونسيبت_طبّق_سلوجيفي": "ap.core.concept_map.slugify",
    "مكتبة_كور_كونسيبت_طبّق_كونسيبت_طبّق": "ap.core.concept_map.ConceptMap",
    "مكتبة_كور_كونسيبت_طبّق_كونسيبت_طبّق_أضف_توبيك": "ap.core.concept_map.ConceptMap.add_topic",
    "مكتبة_كور_كونسيبت_طبّق_كونسيبت_طبّق_أضف_ريلاتيونشيب": "ap.core.concept_map.ConceptMap.add_relationship",
    "مكتبة_كور_كونسيبت_طبّق_كونسيبت_طبّق_أضف_كونسيبت": "ap.core.concept_map.ConceptMap.add_concept",
    "مكتبة_كور_كونسيبت_طبّق_كونسيبت_طبّق_أضف_كونسيبت_إلى_مودول": "ap.core.concept_map.ConceptMap.add_concept_to_module",
    "مكتبة_كور_كونسيبت_طبّق_كونسيبت_طبّق_أضف_مودول": "ap.core.concept_map.ConceptMap.add_module",
    "مكتبة_كور_كونسيبت_طبّق_كونسيبت_طبّق_احذف_توبيك": "ap.core.concept_map.ConceptMap.remove_topic",
    "مكتبة_كور_كونسيبت_طبّق_كونسيبت_طبّق_احذف_ريلاتيونشيب": "ap.core.concept_map.ConceptMap.remove_relationship",
    "مكتبة_كور_كونسيبت_طبّق_كونسيبت_طبّق_توبيك_يكسيستس": "ap.core.concept_map.ConceptMap.topic_exists",
    "مكتبة_كور_كونسيبت_طبّق_كونسيبت_طبّق_جلب_افتراضي_توبيك_يد": "ap.core.concept_map.ConceptMap.get_default_topic_id",
    "مكتبة_كور_كونسيبت_طبّق_كونسيبت_طبّق_جلب_توبيك": "ap.core.concept_map.ConceptMap.get_topic",
    "مكتبة_كور_كونسيبت_طبّق_كونسيبت_طبّق_جلب_توبيك_حسب_كونسيبت": "ap.core.concept_map.ConceptMap.get_topic_by_concept",
    "مكتبة_كور_كونسيبت_طبّق_كونسيبت_طبّق_جلب_جراف_بيانات": "ap.core.concept_map.ConceptMap.get_graph_data",
    "مكتبة_كور_كونسيبت_طبّق_كونسيبت_طبّق_جلب_كل_كونسيبتس_فلات": "ap.core.concept_map.ConceptMap.get_all_concepts_flat",
    "مكتبة_كور_كونسيبت_طبّق_كونسيبت_طبّق_جلب_كونسيبت": "ap.core.concept_map.ConceptMap.get_concept",
    "مكتبة_كور_كونسيبت_طبّق_كونسيبت_طبّق_جلب_كونسيبت_ريلاتيونشيبس": "ap.core.concept_map.ConceptMap.get_concept_relationships",
    "مكتبة_كور_كونسيبت_طبّق_كونسيبت_طبّق_جلب_مودول": "ap.core.concept_map.ConceptMap.get_module",
    "مكتبة_كور_كونسيبت_طبّق_كونسيبت_طبّق_حدّث_ستاتوس": "ap.core.concept_map.ConceptMap.update_status",
    "مكتبة_كور_كونسيبت_طبّق_كونسيبت_طبّق_حدّث_ماستيري": "ap.core.concept_map.ConceptMap.update_mastery",
    "مكتبة_كور_كونسيبت_طبّق_كونسيبت_طبّق_ساف": "ap.core.concept_map.ConceptMap.save",
    "مكتبة_كور_كونسيبت_طبّق_كونسيبت_طبّق_قائمة_توبيكس": "ap.core.concept_map.ConceptMap.list_topics",
    "مكتبة_كور_كونسيبت_فاليداتور_فاليدات_كونسيبت_طبّق_كواليتي": "ap.core.concept_validator.validate_concept_map_quality",
    "مكتبة_كور_كونسيبت_فاليداتور_فاليداتيون_نتيجة": "ap.core.concept_validator.ValidationResult",
    "مكتبة_كور_كونسيبت_فاليداتور_كونسيبت_فاليداتور": "ap.core.concept_validator.ConceptValidator",
    "مكتبة_كور_كونسيبت_فاليداتور_كونسيبت_فاليداتور_جلب_كواليتي_سكور": "ap.core.concept_validator.ConceptValidator.get_quality_score",
    "مكتبة_كور_كونسيبت_فاليداتور_كونسيبت_فاليداتور_سوجيست_يمبروفيمينتس": "ap.core.concept_validator.ConceptValidator.suggest_improvements",
    "مكتبة_كور_كونسيبت_فاليداتور_كونسيبت_فاليداتور_فاليدات_كونسيبت": "ap.core.concept_validator.ConceptValidator.validate_concept",
    "مكتبة_كور_كونسيبت_فاليداتور_كونسيبت_فاليداتور_فاليدات_كونسيبت_قائمة": "ap.core.concept_validator.ConceptValidator.validate_concept_list",
    "مكتبة_كور_كويز_كواليتي_تشيكير_كويز_كواليتي_تشيكير": "ap.core.quiz_quality_checker.QuizQualityChecker",
    "مكتبة_كور_كويز_كواليتي_تشيكير_كويز_كواليتي_تشيكير_اناليز_انسوير_ديستريبوتيون": "ap.core.quiz_quality_checker.QuizQualityChecker.analyze_answer_distribution",
    "مكتبة_كور_كويز_كواليتي_تشيكير_كويز_كواليتي_تشيكير_تشيك_اند_يمبروف_كويز": "ap.core.quiz_quality_checker.QuizQualityChecker.check_and_improve_quiz",
    "مكتبة_كور_كويز_كواليتي_تشيكير_كويز_كواليتي_تشيكير_جينيرات_كواليتي_ريبورت": "ap.core.quiz_quality_checker.QuizQualityChecker.generate_quality_report",
    "مكتبة_كور_كويز_كواليتي_تشيكير_كويز_كواليتي_تشيكير_ساف_كواليتي_ريبورت": "ap.core.quiz_quality_checker.QuizQualityChecker.save_quality_report",
    "مكتبة_كور_كويز_كواليتي_تشيكير_كويز_كواليتي_تشيكير_شوفل_كويز_انسويرس": "ap.core.quiz_quality_checker.QuizQualityChecker.shuffle_quiz_answers",
    "مكتبة_كور_وتيلس_استدعاء_ديبسيك_ابي": "ap.core.utils.call_deepseek_api",
    "مكتبة_كور_وتيلس_استدعاء_ديبسيك_ويث_إعادة_محاولة": "ap.core.utils.call_deepseek_with_retry",
    "مكتبة_كور_وتيلس_جلب_ديبسيك_كلينت": "ap.core.utils.get_deepseek_client",
}

AP_CONSTS = {
}

IMPORT_MODULES = ['ap', 'ap.cli', 'ap.cli_commands.display_tree', 'ap.cli_commands.explain', 'ap.cli_commands.generate_map', 'ap.cli_commands.generate_quiz', 'ap.cli_commands.init_config', 'ap.cli_commands.quiz', 'ap.cli_commands.study', 'ap.core.concept_map', 'ap.core.concept_validator', 'ap.core.quiz_quality_checker', 'ap.core.utils']
IMPORT_CHECK = r"(?<![\w.])(?:ap)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AP_HELP = [
    "# ap - مكتبة ap للغة APL",
]

_AP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ap_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AP_CONSTS:
        return AP_CONSTS[word]
    if word in AP_FUNCS:
        return AP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AP_TOKEN.sub(_ap_replace, text)
