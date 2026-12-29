Last updated: 2026-12-28

# مكتبة ap للغة APL

مكتبة ap للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `ap`.

## التثبيت

```
عمار مكتبة تحميل ap
```

أو من داخل مشروعك:

```apl
استورد ap
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `ap`، فلازم تكون متسطبة:

```
pip install ap-cli
```

## الكلمات اللي بتضيفها

**74 عنصراً عربياً** (الدوال: 74، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مكتبة_كلي_ستودي_كوماند` | `ap.cli.study_command` | دالة |
| `مكتبة_كلي_كوماندس_جينيرات_طبّق_إنشاء_كونسيبت_طبّق_برومبت` | `ap.cli_commands.generate_map.create_concept_map_prompt` | دالة |
| `مكتبة_كلي_كوماندس_جينيرات_طبّق_جينيرات_طبّق` | `ap.cli_commands.generate_map.generate_map` | دالة |
| `مكتبة_كلي_كوماندس_جينيرات_كويز_إنشاء_كويز_برومبت` | `ap.cli_commands.generate_quiz.create_quiz_prompt` | دالة |
| `مكتبة_كلي_كوماندس_جينيرات_كويز_باراليل_كويز_جينيراتور` | `ap.cli_commands.generate_quiz.ParallelQuizGenerator` | دالة |
| `مكتبة_كلي_كوماندس_جينيرات_كويز_باراليل_كويز_جينيراتور_إنشاء_مقطع_برومبت` | `ap.cli_commands.generate_quiz.ParallelQuizGenerator.create_chunk_prompt` | دالة |
| `مكتبة_كلي_كوماندس_جينيرات_كويز_باراليل_كويز_جينيراتور_احذف_دوبليكات_كويستيونس` | `ap.cli_commands.generate_quiz.ParallelQuizGenerator.remove_duplicate_questions` | دالة |
| `مكتبة_كلي_كوماندس_جينيرات_كويز_باراليل_كويز_جينيراتور_جينيرات_باراليل_كويز` | `ap.cli_commands.generate_quiz.ParallelQuizGenerator.generate_parallel_quiz` | دالة |
| `مكتبة_كلي_كوماندس_جينيرات_كويز_باراليل_كويز_جينيراتور_جينيرات_مقطع_كويستيونس` | `ap.cli_commands.generate_quiz.ParallelQuizGenerator.generate_chunk_questions` | دالة |
| `مكتبة_كلي_كوماندس_جينيرات_كويز_باراليل_كويز_جينيراتور_كالكولات_سيميلاريتي` | `ap.cli_commands.generate_quiz.ParallelQuizGenerator.calculate_similarity` | دالة |
| `مكتبة_كلي_كوماندس_جينيرات_كويز_باراليل_كويز_جينيراتور_ميرج_اند_وبتيميز_ريسولتس` | `ap.cli_commands.generate_quiz.ParallelQuizGenerator.merge_and_optimize_results` | دالة |
| `مكتبة_كلي_كوماندس_جينيرات_كويز_باراليل_كويز_جينيراتور_يكستراكت_كيوردس` | `ap.cli_commands.generate_quiz.ParallelQuizGenerator.extract_keywords` | دالة |
| `مكتبة_كلي_كوماندس_جينيرات_كويز_جينيرات_كويز` | `ap.cli_commands.generate_quiz.generate_quiz` | دالة |
| `مكتبة_كلي_كوماندس_جينيرات_كويز_جينيرات_كويز_ينتيرنال` | `ap.cli_commands.generate_quiz.generate_quiz_internal` | دالة |
| `مكتبة_كلي_كوماندس_جينيرات_كويز_جينيراتيون_نتيجة` | `ap.cli_commands.generate_quiz.GenerationResult` | دالة |
| `مكتبة_كلي_كوماندس_جينيرات_كويز_كونتينت_مقطع` | `ap.cli_commands.generate_quiz.ContentChunk` | دالة |
| `مكتبة_كلي_كوماندس_ديسبلي_تري_جلب_ستاتوس_يكون_فروم_كونسيبت` | `ap.cli_commands.display_tree.get_status_icon_from_concept` | دالة |
| `مكتبة_كلي_كوماندس_ديسبلي_تري_ديسبلي_تري` | `ap.cli_commands.display_tree.display_tree` | دالة |
| `مكتبة_كلي_كوماندس_ديسبلي_تري_ديسبلي_توبيك_ديتيلس` | `ap.cli_commands.display_tree.display_topic_details` | دالة |
| `مكتبة_كلي_كوماندس_ديسبلي_تري_ديسبلي_جلوبال_وفيرفيو` | `ap.cli_commands.display_tree.display_global_overview` | دالة |
| `مكتبة_كلي_كوماندس_ديسبلي_تري_سوجيست_افيلابل_توبيكس` | `ap.cli_commands.display_tree.suggest_available_topics` | دالة |
| `مكتبة_كلي_كوماندس_ستودي_ستودي` | `ap.cli_commands.study.study` | دالة |
| `مكتبة_كلي_كوماندس_ستودي_ستودي_حالة` | `ap.cli_commands.study.StudyState` | دالة |
| `مكتبة_كلي_كوماندس_ستودي_ستودي_حالة_جلب_بروجريس_سوماري` | `ap.cli_commands.study.StudyState.get_progress_summary` | دالة |
| `مكتبة_كلي_كوماندس_ستودي_ستودي_حالة_ساف_حالة` | `ap.cli_commands.study.StudyState.save_state` | دالة |
| `مكتبة_كلي_كوماندس_ستودي_ستودي_حالة_كلينوب` | `ap.cli_commands.study.StudyState.cleanup` | دالة |
| `مكتبة_كلي_كوماندس_ستودي_ستودي_حالة_مارك_ستيب_كومبليتيد` | `ap.cli_commands.study.StudyState.mark_step_completed` | دالة |
| `مكتبة_كلي_كوماندس_ستودي_ستودي_حالة_هل_ستيب_كومبليتيد` | `ap.cli_commands.study.StudyState.is_step_completed` | دالة |
| `مكتبة_كلي_كوماندس_ستودي_شو_بروجريس_بار` | `ap.cli_commands.study.show_progress_bar` | دالة |
| `مكتبة_كلي_كوماندس_ستودي_شو_ستيب_ستاتوس` | `ap.cli_commands.study.show_step_status` | دالة |
| `مكتبة_كلي_كوماندس_كويز_كويز` | `ap.cli_commands.quiz.quiz` | دالة |
| `مكتبة_كلي_كوماندس_يكسبلين_إنشاء_يكسبلاناتيون_برومبت` | `ap.cli_commands.explain.create_explanation_prompt` | دالة |
| `مكتبة_كلي_كوماندس_يكسبلين_اناليز_دوكومينت_ستروكتور` | `ap.cli_commands.explain.analyze_document_structure` | دالة |
| `مكتبة_كلي_كوماندس_يكسبلين_يكسبلين` | `ap.cli_commands.explain.explain` | دالة |
| `مكتبة_كلي_كوماندس_ينيت_إعداد_ينيت_إعداد` | `ap.cli_commands.init_config.init_config` | دالة |
| `مكتبة_كلي_مين` | `ap.cli.main` | دالة |
| `مكتبة_كور_كونسيبت_طبّق_سلوجيفي` | `ap.core.concept_map.slugify` | دالة |
| `مكتبة_كور_كونسيبت_طبّق_كونسيبت_طبّق` | `ap.core.concept_map.ConceptMap` | دالة |
| `مكتبة_كور_كونسيبت_طبّق_كونسيبت_طبّق_أضف_توبيك` | `ap.core.concept_map.ConceptMap.add_topic` | دالة |
| `مكتبة_كور_كونسيبت_طبّق_كونسيبت_طبّق_أضف_ريلاتيونشيب` | `ap.core.concept_map.ConceptMap.add_relationship` | دالة |
| `مكتبة_كور_كونسيبت_طبّق_كونسيبت_طبّق_أضف_كونسيبت` | `ap.core.concept_map.ConceptMap.add_concept` | دالة |
| `مكتبة_كور_كونسيبت_طبّق_كونسيبت_طبّق_أضف_كونسيبت_إلى_مودول` | `ap.core.concept_map.ConceptMap.add_concept_to_module` | دالة |
| `مكتبة_كور_كونسيبت_طبّق_كونسيبت_طبّق_أضف_مودول` | `ap.core.concept_map.ConceptMap.add_module` | دالة |
| `مكتبة_كور_كونسيبت_طبّق_كونسيبت_طبّق_احذف_توبيك` | `ap.core.concept_map.ConceptMap.remove_topic` | دالة |
| `مكتبة_كور_كونسيبت_طبّق_كونسيبت_طبّق_احذف_ريلاتيونشيب` | `ap.core.concept_map.ConceptMap.remove_relationship` | دالة |
| `مكتبة_كور_كونسيبت_طبّق_كونسيبت_طبّق_توبيك_يكسيستس` | `ap.core.concept_map.ConceptMap.topic_exists` | دالة |
| `مكتبة_كور_كونسيبت_طبّق_كونسيبت_طبّق_جلب_افتراضي_توبيك_يد` | `ap.core.concept_map.ConceptMap.get_default_topic_id` | دالة |
| `مكتبة_كور_كونسيبت_طبّق_كونسيبت_طبّق_جلب_توبيك` | `ap.core.concept_map.ConceptMap.get_topic` | دالة |
| `مكتبة_كور_كونسيبت_طبّق_كونسيبت_طبّق_جلب_توبيك_حسب_كونسيبت` | `ap.core.concept_map.ConceptMap.get_topic_by_concept` | دالة |
| `مكتبة_كور_كونسيبت_طبّق_كونسيبت_طبّق_جلب_جراف_بيانات` | `ap.core.concept_map.ConceptMap.get_graph_data` | دالة |
| `مكتبة_كور_كونسيبت_طبّق_كونسيبت_طبّق_جلب_كل_كونسيبتس_فلات` | `ap.core.concept_map.ConceptMap.get_all_concepts_flat` | دالة |
| `مكتبة_كور_كونسيبت_طبّق_كونسيبت_طبّق_جلب_كونسيبت` | `ap.core.concept_map.ConceptMap.get_concept` | دالة |
| `مكتبة_كور_كونسيبت_طبّق_كونسيبت_طبّق_جلب_كونسيبت_ريلاتيونشيبس` | `ap.core.concept_map.ConceptMap.get_concept_relationships` | دالة |
| `مكتبة_كور_كونسيبت_طبّق_كونسيبت_طبّق_جلب_مودول` | `ap.core.concept_map.ConceptMap.get_module` | دالة |
| `مكتبة_كور_كونسيبت_طبّق_كونسيبت_طبّق_حدّث_ستاتوس` | `ap.core.concept_map.ConceptMap.update_status` | دالة |
| `مكتبة_كور_كونسيبت_طبّق_كونسيبت_طبّق_حدّث_ماستيري` | `ap.core.concept_map.ConceptMap.update_mastery` | دالة |
| `مكتبة_كور_كونسيبت_طبّق_كونسيبت_طبّق_ساف` | `ap.core.concept_map.ConceptMap.save` | دالة |
| `مكتبة_كور_كونسيبت_طبّق_كونسيبت_طبّق_قائمة_توبيكس` | `ap.core.concept_map.ConceptMap.list_topics` | دالة |
| `مكتبة_كور_كونسيبت_فاليداتور_فاليدات_كونسيبت_طبّق_كواليتي` | `ap.core.concept_validator.validate_concept_map_quality` | دالة |
| `مكتبة_كور_كونسيبت_فاليداتور_فاليداتيون_نتيجة` | `ap.core.concept_validator.ValidationResult` | دالة |
| `مكتبة_كور_كونسيبت_فاليداتور_كونسيبت_فاليداتور` | `ap.core.concept_validator.ConceptValidator` | دالة |
| `مكتبة_كور_كونسيبت_فاليداتور_كونسيبت_فاليداتور_جلب_كواليتي_سكور` | `ap.core.concept_validator.ConceptValidator.get_quality_score` | دالة |
| `مكتبة_كور_كونسيبت_فاليداتور_كونسيبت_فاليداتور_سوجيست_يمبروفيمينتس` | `ap.core.concept_validator.ConceptValidator.suggest_improvements` | دالة |
| `مكتبة_كور_كونسيبت_فاليداتور_كونسيبت_فاليداتور_فاليدات_كونسيبت` | `ap.core.concept_validator.ConceptValidator.validate_concept` | دالة |
| `مكتبة_كور_كونسيبت_فاليداتور_كونسيبت_فاليداتور_فاليدات_كونسيبت_قائمة` | `ap.core.concept_validator.ConceptValidator.validate_concept_list` | دالة |
| `مكتبة_كور_كويز_كواليتي_تشيكير_كويز_كواليتي_تشيكير` | `ap.core.quiz_quality_checker.QuizQualityChecker` | دالة |
| `مكتبة_كور_كويز_كواليتي_تشيكير_كويز_كواليتي_تشيكير_اناليز_انسوير_ديستريبوتيون` | `ap.core.quiz_quality_checker.QuizQualityChecker.analyze_answer_distribution` | دالة |
| `مكتبة_كور_كويز_كواليتي_تشيكير_كويز_كواليتي_تشيكير_تشيك_اند_يمبروف_كويز` | `ap.core.quiz_quality_checker.QuizQualityChecker.check_and_improve_quiz` | دالة |
| `مكتبة_كور_كويز_كواليتي_تشيكير_كويز_كواليتي_تشيكير_جينيرات_كواليتي_ريبورت` | `ap.core.quiz_quality_checker.QuizQualityChecker.generate_quality_report` | دالة |
| `مكتبة_كور_كويز_كواليتي_تشيكير_كويز_كواليتي_تشيكير_ساف_كواليتي_ريبورت` | `ap.core.quiz_quality_checker.QuizQualityChecker.save_quality_report` | دالة |
| `مكتبة_كور_كويز_كواليتي_تشيكير_كويز_كواليتي_تشيكير_شوفل_كويز_انسويرس` | `ap.core.quiz_quality_checker.QuizQualityChecker.shuffle_quiz_answers` | دالة |
| `مكتبة_كور_وتيلس_استدعاء_ديبسيك_ابي` | `ap.core.utils.call_deepseek_api` | دالة |
| `مكتبة_كور_وتيلس_استدعاء_ديبسيك_ويث_إعادة_محاولة` | `ap.core.utils.call_deepseek_with_retry` | دالة |
| `مكتبة_كور_وتيلس_جلب_ديبسيك_كلينت` | `ap.core.utils.get_deepseek_client` | دالة |
