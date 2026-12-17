"""مولّد تلقائياً — مكتبة redfish_utilities لـ APL.

مكتبة redfish_utilities للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية redfish_utilities، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

REDFISH_UTILITIES_FUNCS = {
    "ريدفيش_وتيليتيس_اسيمبلي_برينت_اسيمبلي": "redfish_utilities.assembly.print_assembly",
    "ريدفيش_وتيليتيس_اسيمبلي_جلب_اسيمبلي": "redfish_utilities.assembly.get_assembly",
    "ريدفيش_وتيليتيس_اسيمبلي_جلب_اسيمبلي_بيناري_بيانات_وري": "redfish_utilities.assembly.get_assembly_binary_data_uri",
    "ريدفيش_وتيليتيس_اسيمبلي_دونلود_اسيمبلي": "redfish_utilities.assembly.download_assembly",
    "ريدفيش_وتيليتيس_اسيمبلي_ريدفيش_اسيمبلي_نو_بيناري_بيانات_خطأ": "redfish_utilities.assembly.RedfishAssemblyNoBinaryDataError",
    "ريدفيش_وتيليتيس_اسيمبلي_ريدفيش_اسيمبلي_نوت_فاوند_خطأ": "redfish_utilities.assembly.RedfishAssemblyNotFoundError",
    "ريدفيش_وتيليتيس_اسيمبلي_وبلود_اسيمبلي": "redfish_utilities.assembly.upload_assembly",
    "ريدفيش_وتيليتيس_اكاونتس_أضف_وسير": "redfish_utilities.accounts.add_user",
    "ريدفيش_وتيليتيس_اكاونتس_احذف_وسير": "redfish_utilities.accounts.delete_user",
    "ريدفيش_وتيليتيس_اكاونتس_برينت_وسيرس": "redfish_utilities.accounts.print_users",
    "ريدفيش_وتيليتيس_اكاونتس_جلب_اكاونت_كوليكتيون": "redfish_utilities.accounts.get_account_collection",
    "ريدفيش_وتيليتيس_اكاونتس_جلب_وسير": "redfish_utilities.accounts.get_user",
    "ريدفيش_وتيليتيس_اكاونتس_جلب_وسيرس": "redfish_utilities.accounts.get_users",
    "ريدفيش_وتيليتيس_اكاونتس_ريدفيش_اكاونت_كوليكتيون_نوت_فاوند_خطأ": "redfish_utilities.accounts.RedfishAccountCollectionNotFoundError",
    "ريدفيش_وتيليتيس_اكاونتس_ريدفيش_اكاونت_نوت_اديد_خطأ": "redfish_utilities.accounts.RedfishAccountNotAddedError",
    "ريدفيش_وتيليتيس_اكاونتس_ريدفيش_اكاونت_نوت_فاوند_خطأ": "redfish_utilities.accounts.RedfishAccountNotFoundError",
    "ريدفيش_وتيليتيس_اكاونتس_موديفي_وسير": "redfish_utilities.accounts.modify_user",
    "ريدفيش_وتيليتيس_بوير_يكويبمينت_برينت_بوير_يكويبمينت": "redfish_utilities.power_equipment.print_power_equipment",
    "ريدفيش_وتيليتيس_بوير_يكويبمينت_برينت_بوير_يكويبمينت_سوماري": "redfish_utilities.power_equipment.print_power_equipment_summary",
    "ريدفيش_وتيليتيس_بوير_يكويبمينت_برينت_بوير_يكويبمينت_يليكتريكال": "redfish_utilities.power_equipment.print_power_equipment_electrical",
    "ريدفيش_وتيليتيس_بوير_يكويبمينت_برينت_بوير_يكويبمينت_يليكتريكال_سوماري": "redfish_utilities.power_equipment.print_power_equipment_electrical_summary",
    "ريدفيش_وتيليتيس_بوير_يكويبمينت_بوير_يكويبمينت_أنواع": "redfish_utilities.power_equipment.power_equipment_types",
    "ريدفيش_وتيليتيس_بوير_يكويبمينت_بوير_يكويبمينت_يليكتريكال_أنواع": "redfish_utilities.power_equipment.power_equipment_electrical_types",
    "ريدفيش_وتيليتيس_بوير_يكويبمينت_جلب_بوير_يكويبمينت": "redfish_utilities.power_equipment.get_power_equipment",
    "ريدفيش_وتيليتيس_بوير_يكويبمينت_جلب_بوير_يكويبمينت_سوماري": "redfish_utilities.power_equipment.get_power_equipment_summary",
    "ريدفيش_وتيليتيس_بوير_يكويبمينت_جلب_بوير_يكويبمينت_يدس": "redfish_utilities.power_equipment.get_power_equipment_ids",
    "ريدفيش_وتيليتيس_بوير_يكويبمينت_جلب_بوير_يكويبمينت_يليكتريكال": "redfish_utilities.power_equipment.get_power_equipment_electrical",
    "ريدفيش_وتيليتيس_بوير_يكويبمينت_ريدفيش_بوير_يكويبمينت_نوت_فاوند_خطأ": "redfish_utilities.power_equipment.RedfishPowerEquipmentNotFoundError",
    "ريدفيش_وتيليتيس_بوير_يكويبمينت_ريدفيش_بوير_يكويبمينت_يليكتريكال_نوت_فاوند_خطأ": "redfish_utilities.power_equipment.RedfishPowerEquipmentElectricalNotFoundError",
    "ريدفيش_وتيليتيس_تاسكس_بول_تاسك_مونيتور": "redfish_utilities.tasks.poll_task_monitor",
    "ريدفيش_وتيليتيس_ثيرمال_يكويبمينت_برينت_ثيرمال_يكويبمينت": "redfish_utilities.thermal_equipment.print_thermal_equipment",
    "ريدفيش_وتيليتيس_ثيرمال_يكويبمينت_برينت_ثيرمال_يكويبمينت_سوماري": "redfish_utilities.thermal_equipment.print_thermal_equipment_summary",
    "ريدفيش_وتيليتيس_ثيرمال_يكويبمينت_برينت_ثيرمال_يكويبمينت_كومبونينت": "redfish_utilities.thermal_equipment.print_thermal_equipment_component",
    "ريدفيش_وتيليتيس_ثيرمال_يكويبمينت_برينت_ثيرمال_يكويبمينت_كومبونينت_سوماري": "redfish_utilities.thermal_equipment.print_thermal_equipment_component_summary",
    "ريدفيش_وتيليتيس_ثيرمال_يكويبمينت_برينت_ثيرمال_يكويبمينت_ليك_ديتيكتور_سوماري": "redfish_utilities.thermal_equipment.print_thermal_equipment_leak_detector_summary",
    "ريدفيش_وتيليتيس_ثيرمال_يكويبمينت_ثيرمال_يكويبمينت_أنواع": "redfish_utilities.thermal_equipment.thermal_equipment_types",
    "ريدفيش_وتيليتيس_ثيرمال_يكويبمينت_ثيرمال_يكويبمينت_كومبونينت_أنواع": "redfish_utilities.thermal_equipment.thermal_equipment_component_types",
    "ريدفيش_وتيليتيس_ثيرمال_يكويبمينت_جلب_ثيرمال_يكويبمينت": "redfish_utilities.thermal_equipment.get_thermal_equipment",
    "ريدفيش_وتيليتيس_ثيرمال_يكويبمينت_جلب_ثيرمال_يكويبمينت_سوماري": "redfish_utilities.thermal_equipment.get_thermal_equipment_summary",
    "ريدفيش_وتيليتيس_ثيرمال_يكويبمينت_جلب_ثيرمال_يكويبمينت_كومبونينت": "redfish_utilities.thermal_equipment.get_thermal_equipment_component",
    "ريدفيش_وتيليتيس_ثيرمال_يكويبمينت_جلب_ثيرمال_يكويبمينت_يدس": "redfish_utilities.thermal_equipment.get_thermal_equipment_ids",
    "ريدفيش_وتيليتيس_ثيرمال_يكويبمينت_جلب_كولانت_نص": "redfish_utilities.thermal_equipment.get_coolant_string",
    "ريدفيش_وتيليتيس_ثيرمال_يكويبمينت_ريدفيش_ثيرمال_يكويبمينت_كومبونينت_نوت_فاوند_خطأ": "redfish_utilities.thermal_equipment.RedfishThermalEquipmentComponentNotFoundError",
    "ريدفيش_وتيليتيس_ثيرمال_يكويبمينت_ريدفيش_ثيرمال_يكويبمينت_نوت_فاوند_خطأ": "redfish_utilities.thermal_equipment.RedfishThermalEquipmentNotFoundError",
    "ريدفيش_وتيليتيس_حدّث_برينت_سوفتوار_ينفينتوري": "redfish_utilities.update.print_software_inventory",
    "ريدفيش_وتيليتيس_حدّث_جلب_حجم": "redfish_utilities.update.get_size",
    "ريدفيش_وتيليتيس_حدّث_جلب_حدّث_سيرفيك": "redfish_utilities.update.get_update_service",
    "ريدفيش_وتيليتيس_حدّث_جلب_سيمبل_حدّث_معلومات": "redfish_utilities.update.get_simple_update_info",
    "ريدفيش_وتيليتيس_حدّث_جلب_فيرموار_ينفينتوري": "redfish_utilities.update.get_firmware_inventory",
    "ريدفيش_وتيليتيس_حدّث_ريدفيش_حدّث_سيرفيك_نوت_فاوند_خطأ": "redfish_utilities.update.RedfishUpdateServiceNotFoundError",
    "ريدفيش_وتيليتيس_حدّث_ريدفيش_فيرموار_ينفينتوري_نوت_فاوند_خطأ": "redfish_utilities.update.RedfishFirmwareInventoryNotFoundError",
    "ريدفيش_وتيليتيس_حدّث_سيمبل_حدّث": "redfish_utilities.update.simple_update",
    "ريدفيش_وتيليتيس_حدّث_مولتيبارت_بوش_حدّث": "redfish_utilities.update.multipart_push_update",
    "ريدفيش_وتيليتيس_حدّث_وبيراتيون_ابلي_تيميس": "redfish_utilities.update.operation_apply_times",
    "ريدفيش_وتيليتيس_سيرتيفيكاتيس_احذف_سيرتيفيكات": "redfish_utilities.certificates.delete_certificate",
    "ريدفيش_وتيليتيس_سيرتيفيكاتيس_برينت_سيرتيفيكاتيس": "redfish_utilities.certificates.print_certificates",
    "ريدفيش_وتيليتيس_سيرتيفيكاتيس_بويلد_يدينتيفير_نص": "redfish_utilities.certificates.build_identifier_string",
    "ريدفيش_وتيليتيس_سيرتيفيكاتيس_جلب_جينيرات_كسر_معلومات": "redfish_utilities.certificates.get_generate_csr_info",
    "ريدفيش_وتيليتيس_سيرتيفيكاتيس_جلب_سيرتيفيكات_سيرفيك": "redfish_utilities.certificates.get_certificate_service",
    "ريدفيش_وتيليتيس_سيرتيفيكاتيس_جلب_كل_سيرتيفيكاتيس": "redfish_utilities.certificates.get_all_certificates",
    "ريدفيش_وتيليتيس_سيرتيفيكاتيس_جينيرات_كسر": "redfish_utilities.certificates.generate_csr",
    "ريدفيش_وتيليتيس_سيرتيفيكاتيس_ريدفيش_جينيرات_CSR_اكتيون_نوت_فاوند_خطأ": "redfish_utilities.certificates.RedfishGenerateCSRActionNotFoundError",
    "ريدفيش_وتيليتيس_سيرتيفيكاتيس_ريدفيش_ريبلاك_سيرتيفيكات_اكتيون_نوت_فاوند_خطأ": "redfish_utilities.certificates.RedfishReplaceCertificateActionNotFoundError",
    "ريدفيش_وتيليتيس_سيرتيفيكاتيس_ريدفيش_سيرتيفيكات_سيرفيك_نوت_فاوند_خطأ": "redfish_utilities.certificates.RedfishCertificateServiceNotFoundError",
    "ريدفيش_وتيليتيس_سيرتيفيكاتيس_ريدفيش_سيرتيفيكات_لوكاتيونس_نوت_فاوند_خطأ": "redfish_utilities.certificates.RedfishCertificateLocationsNotFoundError",
    "ريدفيش_وتيليتيس_سيرتيفيكاتيس_ينستال_سيرتيفيكات": "redfish_utilities.certificates.install_certificate",
    "ريدفيش_وتيليتيس_سيستيمس_أدرج_فيرتوال_ميديا": "redfish_utilities.systems.insert_virtual_media",
    "ريدفيش_وتيليتيس_سيستيمس_برينت_سيستيم_بوت": "redfish_utilities.systems.print_system_boot",
    "ريدفيش_وتيليتيس_سيستيمس_برينت_سيستيم_بيوس": "redfish_utilities.systems.print_system_bios",
    "ريدفيش_وتيليتيس_سيستيمس_برينت_فيرتوال_ميديا": "redfish_utilities.systems.print_virtual_media",
    "ريدفيش_وتيليتيس_سيستيمس_جلب_سيستيم": "redfish_utilities.systems.get_system",
    "ريدفيش_وتيليتيس_سيستيمس_جلب_سيستيم_بوت": "redfish_utilities.systems.get_system_boot",
    "ريدفيش_وتيليتيس_سيستيمس_جلب_سيستيم_بيوس": "redfish_utilities.systems.get_system_bios",
    "ريدفيش_وتيليتيس_سيستيمس_جلب_سيستيم_بيوس_سيتينجس": "redfish_utilities.systems.get_system_bios_settings",
    "ريدفيش_وتيليتيس_سيستيمس_جلب_سيستيم_ريسيت_معلومات": "redfish_utilities.systems.get_system_reset_info",
    "ريدفيش_وتيليتيس_سيستيمس_جلب_سيستيم_يدس": "redfish_utilities.systems.get_system_ids",
    "ريدفيش_وتيليتيس_سيستيمس_جلب_فيرتوال_ميديا": "redfish_utilities.systems.get_virtual_media",
    "ريدفيش_وتيليتيس_سيستيمس_جلب_فيرتوال_ميديا_كوليكتيون": "redfish_utilities.systems.get_virtual_media_collection",
    "ريدفيش_وتيليتيس_سيستيمس_ريدفيش_سيستيم_بوت_نوت_فاوند_خطأ": "redfish_utilities.systems.RedfishSystemBootNotFoundError",
    "ريدفيش_وتيليتيس_سيستيمس_ريدفيش_سيستيم_بيوس_نوت_فاوند_خطأ": "redfish_utilities.systems.RedfishSystemBiosNotFoundError",
    "ريدفيش_وتيليتيس_سيستيمس_ريدفيش_سيستيم_بيوس_ينفاليد_سيتينجس_خطأ": "redfish_utilities.systems.RedfishSystemBiosInvalidSettingsError",
    "ريدفيش_وتيليتيس_سيستيمس_ريدفيش_سيستيم_ريسيت_بيوس_نوت_فاوند_خطأ": "redfish_utilities.systems.RedfishSystemResetBiosNotFoundError",
    "ريدفيش_وتيليتيس_سيستيمس_ريدفيش_سيستيم_ريسيت_نوت_فاوند_خطأ": "redfish_utilities.systems.RedfishSystemResetNotFoundError",
    "ريدفيش_وتيليتيس_سيستيمس_ريدفيش_سيستيم_نوت_فاوند_خطأ": "redfish_utilities.systems.RedfishSystemNotFoundError",
    "ريدفيش_وتيليتيس_سيستيمس_ريدفيش_فيرتوال_ميديا_نوت_فاوند_خطأ": "redfish_utilities.systems.RedfishVirtualMediaNotFoundError",
    "ريدفيش_وتيليتيس_سيستيمس_ريدفيش_نو_اكسيبتابل_فيرتوال_ميديا_خطأ": "redfish_utilities.systems.RedfishNoAcceptableVirtualMediaError",
    "ريدفيش_وتيليتيس_سيستيمس_ريسيت_سيستيم_بيوس": "redfish_utilities.systems.reset_system_bios",
    "ريدفيش_وتيليتيس_سيستيمس_سيستيم_ريسيت": "redfish_utilities.systems.system_reset",
    "ريدفيش_وتيليتيس_سيستيمس_ضبط_سيستيم_بوت": "redfish_utilities.systems.set_system_boot",
    "ريدفيش_وتيليتيس_سيستيمس_ضبط_سيستيم_بيوس": "redfish_utilities.systems.set_system_bios",
    "ريدفيش_وتيليتيس_سيستيمس_يجيكت_فيرتوال_ميديا": "redfish_utilities.systems.eject_virtual_media",
    "ريدفيش_وتيليتيس_سينسورس_برينت_سينسورس": "redfish_utilities.sensors.print_sensors",
    "ريدفيش_وتيليتيس_سينسورس_جلب_انالوج_ستاتوس_سمال": "redfish_utilities.sensors.get_analog_status_small",
    "ريدفيش_وتيليتيس_سينسورس_جلب_انالوج_ستاتوس_فول": "redfish_utilities.sensors.get_analog_status_full",
    "ريدفيش_وتيليتيس_سينسورس_جلب_ديسكريت_ستاتوس": "redfish_utilities.sensors.get_discrete_status",
    "ريدفيش_وتيليتيس_سينسورس_جلب_ستاتوس": "redfish_utilities.sensors.get_status",
    "ريدفيش_وتيليتيس_سينسورس_جلب_سينسور_ستاتوس": "redfish_utilities.sensors.get_sensor_status",
    "ريدفيش_وتيليتيس_سينسورس_جلب_سينسورس": "redfish_utilities.sensors.get_sensors",
    "ريدفيش_وتيليتيس_سينسورس_جلب_يكسيربت_ستاتوس": "redfish_utilities.sensors.get_excerpt_status",
    "ريدفيش_وتيليتيس_كوليكتيونس_جلب_كوليكتيون_ميمبير": "redfish_utilities.collections.get_collection_member",
    "ريدفيش_وتيليتيس_كوليكتيونس_جلب_كوليكتيون_ميمبيرس": "redfish_utilities.collections.get_collection_members",
    "ريدفيش_وتيليتيس_كوليكتيونس_جلب_كوليكتيون_يدس": "redfish_utilities.collections.get_collection_ids",
    "ريدفيش_وتيليتيس_كوليكتيونس_ريدفيش_كوليكتيون_ميمبير_نوت_فاوند_خطأ": "redfish_utilities.collections.RedfishCollectionMemberNotFoundError",
    "ريدفيش_وتيليتيس_كوليكتيونس_ريدفيش_كوليكتيون_نوت_فاوند_خطأ": "redfish_utilities.collections.RedfishCollectionNotFoundError",
    "ريدفيش_وتيليتيس_كومبونينت_ينتيجريتي_بارس_سيجنيد_ميسوريمينتس": "redfish_utilities.component_integrity.parse_signed_measurements",
    "ريدفيش_وتيليتيس_كومبونينت_ينتيجريتي_برينت_سيجنيد_ميسوريمينتس": "redfish_utilities.component_integrity.print_signed_measurements",
    "ريدفيش_وتيليتيس_كومبونينت_ينتيجريتي_برينت_كومبونينت_ينتيجريتي_سوماري": "redfish_utilities.component_integrity.print_component_integrity_summary",
    "ريدفيش_وتيليتيس_كومبونينت_ينتيجريتي_جلب_سيجنيد_ميسوريمينتس": "redfish_utilities.component_integrity.get_signed_measurements",
    "ريدفيش_وتيليتيس_كومبونينت_ينتيجريتي_جلب_كومبونينت_ينتيجريتي": "redfish_utilities.component_integrity.get_component_integrity",
    "ريدفيش_وتيليتيس_كومبونينت_ينتيجريتي_جلب_كومبونينت_ينتيجريتي_سوماري": "redfish_utilities.component_integrity.get_component_integrity_summary",
    "ريدفيش_وتيليتيس_كومبونينت_ينتيجريتي_جلب_كومبونينت_ينتيجريتي_يدس": "redfish_utilities.component_integrity.get_component_integrity_ids",
    "ريدفيش_وتيليتيس_كومبونينت_ينتيجريتي_ريدفيش_كومبونينت_ينتيجريتي_جلب_سيجنيد_ميسوريمينتس_نوت_فاوند_خطأ": "redfish_utilities.component_integrity.RedfishComponentIntegrityGetSignedMeasurementsNotFoundError",
    "ريدفيش_وتيليتيس_كومبونينت_ينتيجريتي_ريدفيش_ينفاليد_سيجنيد_ميسوريمينتس": "redfish_utilities.component_integrity.RedfishInvalidSignedMeasurements",
    "ريدفيش_وتيليتيس_كومبونينت_ينتيجريتي_فيريفي_سيجنيد_ميسوريمينتس": "redfish_utilities.component_integrity.verify_signed_measurements",
    "ريدفيش_وتيليتيس_لوجس_امسح_سجل_ينتريس": "redfish_utilities.logs.clear_log_entries",
    "ريدفيش_وتيليتيس_لوجس_برينت_سجل_ينتريس": "redfish_utilities.logs.print_log_entries",
    "ريدفيش_وتيليتيس_لوجس_جلب_سجل_سيرفيك": "redfish_utilities.logs.get_log_service",
    "ريدفيش_وتيليتيس_لوجس_جلب_سجل_سيرفيك_يدس": "redfish_utilities.logs.get_log_service_ids",
    "ريدفيش_وتيليتيس_لوجس_جلب_سجل_ينتريس": "redfish_utilities.logs.get_log_entries",
    "ريدفيش_وتيليتيس_لوجس_دونلود_دياجنوستيك_بيانات": "redfish_utilities.logs.download_diagnostic_data",
    "ريدفيش_وتيليتيس_لوجس_دياجنوستيك_بيانات_أنواع": "redfish_utilities.logs.diagnostic_data_types",
    "ريدفيش_وتيليتيس_لوجس_ريدفيش_امسح_سجل_نوت_فاوند_خطأ": "redfish_utilities.logs.RedfishClearLogNotFoundError",
    "ريدفيش_وتيليتيس_لوجس_ريدفيش_دياجنوستيك_بيانات_نوت_فاوند_خطأ": "redfish_utilities.logs.RedfishDiagnosticDataNotFoundError",
    "ريدفيش_وتيليتيس_لوجس_ريدفيش_سجل_سيرفيك_نوت_فاوند_خطأ": "redfish_utilities.logs.RedfishLogServiceNotFoundError",
    "ريدفيش_وتيليتيس_لوجس_ريدفيش_سجل_ينتريس_نوت_فاوند_خطأ": "redfish_utilities.logs.RedfishLogEntriesNotFoundError",
    "ريدفيش_وتيليتيس_لوجس_ريدفيش_كوليكت_دياجنوستيك_بيانات_نوت_فاوند_خطأ": "redfish_utilities.logs.RedfishCollectDiagnosticDataNotFoundError",
    "ريدفيش_وتيليتيس_لوجس_سجل_كونتينير": "redfish_utilities.logs.log_container",
    "ريدفيش_وتيليتيس_لوجس_كوليكت_دياجنوستيك_بيانات": "redfish_utilities.logs.collect_diagnostic_data",
    "ريدفيش_وتيليتيس_ليسينسيس_احذف_ليسينس": "redfish_utilities.licenses.delete_license",
    "ريدفيش_وتيليتيس_ليسينسيس_برينت_ليسينسيس": "redfish_utilities.licenses.print_licenses",
    "ريدفيش_وتيليتيس_ليسينسيس_جلب_ليسينس_سيرفيك": "redfish_utilities.licenses.get_license_service",
    "ريدفيش_وتيليتيس_ليسينسيس_جلب_ليسينس_كوليكتيون": "redfish_utilities.licenses.get_license_collection",
    "ريدفيش_وتيليتيس_ليسينسيس_جلب_ليسينسيس": "redfish_utilities.licenses.get_licenses",
    "ريدفيش_وتيليتيس_ليسينسيس_ريدفيش_ليسينس_سيرفيك_نوت_فاوند_خطأ": "redfish_utilities.licenses.RedfishLicenseServiceNotFoundError",
    "ريدفيش_وتيليتيس_ليسينسيس_ريدفيش_ليسينس_كوليكتيون_نوت_فاوند_خطأ": "redfish_utilities.licenses.RedfishLicenseCollectionNotFoundError",
    "ريدفيش_وتيليتيس_ليسينسيس_ريدفيش_ليسينس_نوت_فاوند_خطأ": "redfish_utilities.licenses.RedfishLicenseNotFoundError",
    "ريدفيش_وتيليتيس_ليسينسيس_ريدفيش_ينستال_ليسينس_نوت_فاوند_خطأ": "redfish_utilities.licenses.RedfishInstallLicenseNotFoundError",
    "ريدفيش_وتيليتيس_ليسينسيس_ينستال_ليسينس": "redfish_utilities.licenses.install_license",
    "ريدفيش_وتيليتيس_ماناجيرس_برينت_ماناجير": "redfish_utilities.managers.print_manager",
    "ريدفيش_وتيليتيس_ماناجيرس_برينت_ماناجير_نيتورك_بروتوكول": "redfish_utilities.managers.print_manager_network_protocol",
    "ريدفيش_وتيليتيس_ماناجيرس_برينت_ماناجير_يثيرنيت_ينتيرفاك": "redfish_utilities.managers.print_manager_ethernet_interface",
    "ريدفيش_وتيليتيس_ماناجيرس_جلب_ماناجير": "redfish_utilities.managers.get_manager",
    "ريدفيش_وتيليتيس_ماناجيرس_جلب_ماناجير_ريسيت_إلى_ديفاولتس_معلومات": "redfish_utilities.managers.get_manager_reset_to_defaults_info",
    "ريدفيش_وتيليتيس_ماناجيرس_جلب_ماناجير_ريسيت_معلومات": "redfish_utilities.managers.get_manager_reset_info",
    "ريدفيش_وتيليتيس_ماناجيرس_جلب_ماناجير_نيتورك_بروتوكول": "redfish_utilities.managers.get_manager_network_protocol",
    "ريدفيش_وتيليتيس_ماناجيرس_جلب_ماناجير_يثيرنيت_ينتيرفاك": "redfish_utilities.managers.get_manager_ethernet_interface",
    "ريدفيش_وتيليتيس_ماناجيرس_جلب_ماناجير_يثيرنيت_ينتيرفاك_يدس": "redfish_utilities.managers.get_manager_ethernet_interface_ids",
    "ريدفيش_وتيليتيس_ماناجيرس_جلب_ماناجير_يدس": "redfish_utilities.managers.get_manager_ids",
    "ريدفيش_وتيليتيس_ماناجيرس_ريدفيش_ماناجير_ريسيت_إلى_ديفاولتس_نوت_فاوند_خطأ": "redfish_utilities.managers.RedfishManagerResetToDefaultsNotFoundError",
    "ريدفيش_وتيليتيس_ماناجيرس_ريدفيش_ماناجير_ريسيت_نوت_فاوند_خطأ": "redfish_utilities.managers.RedfishManagerResetNotFoundError",
    "ريدفيش_وتيليتيس_ماناجيرس_ريدفيش_ماناجير_نوت_فاوند_خطأ": "redfish_utilities.managers.RedfishManagerNotFoundError",
    "ريدفيش_وتيليتيس_ماناجيرس_ريدفيش_ماناجير_نيتورك_بروتوكول_نوت_فاوند_خطأ": "redfish_utilities.managers.RedfishManagerNetworkProtocolNotFoundError",
    "ريدفيش_وتيليتيس_ماناجيرس_ريدفيش_ماناجير_يث_صحيح_نوت_فاوند_خطأ": "redfish_utilities.managers.RedfishManagerEthIntNotFoundError",
    "ريدفيش_وتيليتيس_ماناجيرس_ضبط_ماناجير": "redfish_utilities.managers.set_manager",
    "ريدفيش_وتيليتيس_ماناجيرس_ضبط_ماناجير_نيتورك_بروتوكول": "redfish_utilities.managers.set_manager_network_protocol",
    "ريدفيش_وتيليتيس_ماناجيرس_ضبط_ماناجير_يثيرنيت_ينتيرفاك": "redfish_utilities.managers.set_manager_ethernet_interface",
    "ريدفيش_وتيليتيس_ماناجيرس_ماناجير_ريسيت": "redfish_utilities.managers.manager_reset",
    "ريدفيش_وتيليتيس_ماناجيرس_ماناجير_ريسيت_إلى_ديفاولتس": "redfish_utilities.managers.manager_reset_to_defaults",
    "ريدفيش_وتيليتيس_ميساجيس_برينت_خطأ_بيلود": "redfish_utilities.messages.print_error_payload",
    "ريدفيش_وتيليتيس_ميساجيس_فيريفي_ريسبونس": "redfish_utilities.messages.verify_response",
    "ريدفيش_وتيليتيس_ميسك_برينت_باسورد_تشانج_ريكويريد_اند_لوجاوت": "redfish_utilities.misc.print_password_change_required_and_logout",
    "ريدفيش_وتيليتيس_ميسك_لوجاوت": "redfish_utilities.misc.logout",
    "ريدفيش_وتيليتيس_يفينت_سيرفيك_إنشاء_يفينت_سوبسكريبتيون": "redfish_utilities.event_service.create_event_subscription",
    "ريدفيش_وتيليتيس_يفينت_سيرفيك_احذف_يفينت_سوبسكريبتيون": "redfish_utilities.event_service.delete_event_subscription",
    "ريدفيش_وتيليتيس_يفينت_سيرفيك_برينت_يفينت_سوبسكريبتيونس": "redfish_utilities.event_service.print_event_subscriptions",
    "ريدفيش_وتيليتيس_يفينت_سيرفيك_برينت_يفينت_سيرفيك": "redfish_utilities.event_service.print_event_service",
    "ريدفيش_وتيليتيس_يفينت_سيرفيك_جلب_يفينت_سوبسكريبتيونس": "redfish_utilities.event_service.get_event_subscriptions",
    "ريدفيش_وتيليتيس_يفينت_سيرفيك_جلب_يفينت_سيرفيك": "redfish_utilities.event_service.get_event_service",
    "ريدفيش_وتيليتيس_يفينت_سيرفيك_ريدفيش_يفينت_سوبسكريبتيون_نوت_فاوند_خطأ": "redfish_utilities.event_service.RedfishEventSubscriptionNotFoundError",
    "ريدفيش_وتيليتيس_يفينت_سيرفيك_ريدفيش_يفينت_سيرفيك_نوت_فاوند_خطأ": "redfish_utilities.event_service.RedfishEventServiceNotFoundError",
    "ريدفيش_وتيليتيس_ينفينتوري_اكتب_سيستيم_ينفينتوري": "redfish_utilities.inventory.write_system_inventory",
    "ريدفيش_وتيليتيس_ينفينتوري_برينت_سيستيم_ينفينتوري": "redfish_utilities.inventory.print_system_inventory",
    "ريدفيش_وتيليتيس_ينفينتوري_جلب_تشاسيس_يدس": "redfish_utilities.inventory.get_chassis_ids",
    "ريدفيش_وتيليتيس_ينفينتوري_جلب_سيستيم_ينفينتوري": "redfish_utilities.inventory.get_system_inventory",
    "ريدفيش_وتيليتيس_ينفينتوري_ريدفيش_تشاسيس_نوت_فاوند_خطأ": "redfish_utilities.inventory.RedfishChassisNotFoundError",
    "ريدفيش_وتيليتيس_ينفينتوري_كاتالوج_اري": "redfish_utilities.inventory.catalog_array",
    "ريدفيش_وتيليتيس_ينفينتوري_كاتالوج_ريساورك": "redfish_utilities.inventory.catalog_resource",
    "ريدفيش_وتيليتيس_ينفينتوري_كاتالوج_كوليكتيون": "redfish_utilities.inventory.catalog_collection",
}

REDFISH_UTILITIES_CONSTS = {
}

IMPORT_MODULES = ['redfish_utilities', 'redfish_utilities.accounts', 'redfish_utilities.assembly', 'redfish_utilities.certificates', 'redfish_utilities.collections', 'redfish_utilities.component_integrity', 'redfish_utilities.event_service', 'redfish_utilities.inventory', 'redfish_utilities.licenses', 'redfish_utilities.logs', 'redfish_utilities.managers', 'redfish_utilities.messages', 'redfish_utilities.misc', 'redfish_utilities.power_equipment', 'redfish_utilities.sensors', 'redfish_utilities.systems', 'redfish_utilities.tasks', 'redfish_utilities.thermal_equipment', 'redfish_utilities.update']
IMPORT_CHECK = r"(?<![\w.])(?:redfish_utilities)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

REDFISH_UTILITIES_HELP = [
    "# redfish_utilities - مكتبة redfish_utilities للغة APL",
]

_REDFISH_UTILITIES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _redfish_utilities_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in REDFISH_UTILITIES_CONSTS:
        return REDFISH_UTILITIES_CONSTS[word]
    if word in REDFISH_UTILITIES_FUNCS:
        return REDFISH_UTILITIES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def REDFISH_UTILITIES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _REDFISH_UTILITIES_TOKEN.sub(_redfish_utilities_replace, text)
