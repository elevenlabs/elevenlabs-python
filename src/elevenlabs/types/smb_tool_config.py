from __future__ import annotations
import typing
from typing import Union
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import Literal
from .utils.base_model import BaseModel
from .tool_interruption_mode import ToolInterruptionMode
from .pre_tool_speech_mode import PreToolSpeechMode
from .dynamic_variable_assignment import DynamicVariableAssignment
from .tool_call_sound_type import ToolCallSoundType
from .tool_call_sound_behavior import ToolCallSoundBehavior
from .tool_error_handling_mode import ToolErrorHandlingMode
from .large_result_handling import LargeResultHandling
from .search_clients_params import SearchClientsParams
from .send_custom_email_params import SendCustomEmailParams
from .list_clients_params import ListClientsParams
from .get_client_by_phone_params import GetClientByPhoneParams
from .create_client_params import CreateClientParams
from .update_client_params import UpdateClientParams
from .delete_client_params import DeleteClientParams
from .list_staff_params import ListStaffParams
from .create_staff_params import CreateStaffParams
from .update_staff_params import UpdateStaffParams
from .delete_staff_params import DeleteStaffParams
from .list_assets_params import ListAssetsParams
from .create_asset_params import CreateAssetParams
from .update_asset_params import UpdateAssetParams
from .delete_asset_params import DeleteAssetParams
from .list_services_params import ListServicesParams
from .create_service_params import CreateServiceParams
from .update_service_params import UpdateServiceParams
from .delete_service_params import DeleteServiceParams
from .list_products_params import ListProductsParams
from .create_product_params import CreateProductParams
from .update_product_params import UpdateProductParams
from .delete_product_params import DeleteProductParams
from .check_service_availability_params import CheckServiceAvailabilityParams
from .create_client_appointment_params import CreateClientAppointmentParams
from .get_client_appointments_params import GetClientAppointmentsParams
from .get_appointment_by_confirmation_number_params import (
    GetAppointmentByConfirmationNumberParams,
)
from .create_order_params import CreateOrderParams
from .get_order_by_confirmation_number_params import GetOrderByConfirmationNumberParams
from .get_client_orders_params import GetClientOrdersParams
from .update_order_params import UpdateOrderParams
from .cancel_order_params import CancelOrderParams
from .schedule_group_session_params import ScheduleGroupSessionParams
from .register_for_group_session_params import RegisterForGroupSessionParams
from .cancel_group_session_registration_params import (
    CancelGroupSessionRegistrationParams,
)
from .update_group_session_seats_params import UpdateGroupSessionSeatsParams
from .cancel_group_session_for_all_params import CancelGroupSessionForAllParams
from .delete_group_session_params import DeleteGroupSessionParams
from .list_calendar_events_params import ListCalendarEventsParams
from .update_calendar_event_params import UpdateCalendarEventParams
from .cancel_calendar_event_params import CancelCalendarEventParams
from .restore_calendar_event_params import RestoreCalendarEventParams
from .delete_calendar_event_params import DeleteCalendarEventParams
from .list_customer_facing_agents_params import ListCustomerFacingAgentsParams
from .get_agent_config_params import GetAgentConfigParams
from .list_agent_rules_params import ListAgentRulesParams
from .create_agent_rule_params import CreateAgentRuleParams
from .update_agent_rule_params import UpdateAgentRuleParams
from .delete_agent_rule_params import DeleteAgentRuleParams
from .list_transfer_rules_params import ListTransferRulesParams
from .create_transfer_rule_params import CreateTransferRuleParams
from .update_transfer_rule_params import UpdateTransferRuleParams
from .delete_transfer_rule_params import DeleteTransferRuleParams
from .list_agent_procedures_params import ListAgentProceduresParams
from .list_agent_references_params import ListAgentReferencesParams
from .get_conversation_details_params import GetConversationDetailsParams
from .create_agent_procedure_params import CreateAgentProcedureParams
from .update_agent_procedure_params import UpdateAgentProcedureParams
from .delete_agent_procedure_params import DeleteAgentProcedureParams
from .list_holidays_params import ListHolidaysParams
from .list_knowledge_gaps_params import ListKnowledgeGapsParams
from .answer_knowledge_gap_params import AnswerKnowledgeGapParams
from .list_new_activity_params import ListNewActivityParams
from .mark_activity_read_params import MarkActivityReadParams
from .create_holiday_params import CreateHolidayParams
from .update_holiday_params import UpdateHolidayParams
from .delete_holiday_params import DeleteHolidayParams
from .get_schedule_params import GetScheduleParams
from .submit_business_info_params import SubmitBusinessInfoParams
from .update_business_info_params import UpdateBusinessInfoParams
from .update_agent_config_params import UpdateAgentConfigParams
from .get_analytics_summary_params import GetAnalyticsSummaryParams
from .get_workspace_plan_params import GetWorkspacePlanParams
from .get_booking_page_settings_params import GetBookingPageSettingsParams
from .update_booking_page_settings_params import UpdateBookingPageSettingsParams
from .update_booking_page_appearance_params import UpdateBookingPageAppearanceParams
from .get_booking_slug_status_params import GetBookingSlugStatusParams
from .confirm_change_params import ConfirmChangeParams
from .set_booking_slug_params import SetBookingSlugParams
from .list_client_interactions_params import ListClientInteractionsParams
from .create_client_interaction_params import CreateClientInteractionParams
from .delete_client_interaction_params import DeleteClientInteractionParams
from .list_locations_params import ListLocationsParams
from .create_location_params import CreateLocationParams
from .update_location_params import UpdateLocationParams
from .delete_location_params import DeleteLocationParams
from .leave_message_params import LeaveMessageParams
from .create_service_quote_request_params import CreateServiceQuoteRequestParams
from .create_product_quote_request_params import CreateProductQuoteRequestParams
from .report_knowledge_gap_params import ReportKnowledgeGapParams
from .opt_in_sms_reminder_params import OptInSmsReminderParams
from .opt_out_sms_reminder_params import OptOutSmsReminderParams
from .trigger_user_verification_params import TriggerUserVerificationParams
from .validate_user_verification_code_params import ValidateUserVerificationCodeParams
from .owner_list_staff_params import OwnerListStaffParams
from .owner_list_assets_params import OwnerListAssetsParams
from .owner_list_locations_params import OwnerListLocationsParams
from .owner_list_services_params import OwnerListServicesParams
from .owner_list_products_params import OwnerListProductsParams
from .owner_get_client_appointments_params import OwnerGetClientAppointmentsParams

SmbToolConfigType = typing.Union[typing.Literal["smb"], typing.Any]


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_SearchClients(SearchClientsParams):
    smb_tool_type: Literal["search_clients"] = Field(default="search_clients")


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_SendCustomEmail(SendCustomEmailParams):
    smb_tool_type: Literal["send_custom_email"] = Field(default="send_custom_email")


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_ListClients(ListClientsParams):
    smb_tool_type: Literal["list_clients"] = Field(default="list_clients")


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_GetClientByPhone(GetClientByPhoneParams):
    smb_tool_type: Literal["get_client_by_phone"] = Field(default="get_client_by_phone")


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_CreateClient(CreateClientParams):
    smb_tool_type: Literal["create_client"] = Field(default="create_client")


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_UpdateClient(UpdateClientParams):
    smb_tool_type: Literal["update_client"] = Field(default="update_client")


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_DeleteClient(DeleteClientParams):
    smb_tool_type: Literal["delete_client"] = Field(default="delete_client")


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_ListStaff(ListStaffParams):
    smb_tool_type: Literal["list_staff"] = Field(default="list_staff")


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_CreateStaff(CreateStaffParams):
    smb_tool_type: Literal["create_staff"] = Field(default="create_staff")


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_UpdateStaff(UpdateStaffParams):
    smb_tool_type: Literal["update_staff"] = Field(default="update_staff")


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_DeleteStaff(DeleteStaffParams):
    smb_tool_type: Literal["delete_staff"] = Field(default="delete_staff")


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_ListAssets(ListAssetsParams):
    smb_tool_type: Literal["list_assets"] = Field(default="list_assets")


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_CreateAsset(CreateAssetParams):
    smb_tool_type: Literal["create_asset"] = Field(default="create_asset")


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_UpdateAsset(UpdateAssetParams):
    smb_tool_type: Literal["update_asset"] = Field(default="update_asset")


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_DeleteAsset(DeleteAssetParams):
    smb_tool_type: Literal["delete_asset"] = Field(default="delete_asset")


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_ListServices(ListServicesParams):
    smb_tool_type: Literal["list_services"] = Field(default="list_services")


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_CreateService(CreateServiceParams):
    smb_tool_type: Literal["create_service"] = Field(default="create_service")


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_UpdateService(UpdateServiceParams):
    smb_tool_type: Literal["update_service"] = Field(default="update_service")


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_DeleteService(DeleteServiceParams):
    smb_tool_type: Literal["delete_service"] = Field(default="delete_service")


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_ListProducts(ListProductsParams):
    smb_tool_type: Literal["list_products"] = Field(default="list_products")


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_CreateProduct(CreateProductParams):
    smb_tool_type: Literal["create_product"] = Field(default="create_product")


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_UpdateProduct(UpdateProductParams):
    smb_tool_type: Literal["update_product"] = Field(default="update_product")


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_DeleteProduct(DeleteProductParams):
    smb_tool_type: Literal["delete_product"] = Field(default="delete_product")


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_CheckServiceAvailability(CheckServiceAvailabilityParams):
    smb_tool_type: Literal["check_service_availability"] = Field(
        default="check_service_availability"
    )


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_CreateClientAppointment(CreateClientAppointmentParams):
    smb_tool_type: Literal["create_client_appointment"] = Field(
        default="create_client_appointment"
    )


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_GetClientAppointments(GetClientAppointmentsParams):
    smb_tool_type: Literal["get_client_appointments"] = Field(
        default="get_client_appointments"
    )


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_GetAppointmentByConfirmationNumber(
    GetAppointmentByConfirmationNumberParams
):
    smb_tool_type: Literal["get_appointment_by_confirmation_number"] = Field(
        default="get_appointment_by_confirmation_number"
    )


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_CreateOrder(CreateOrderParams):
    smb_tool_type: Literal["create_order"] = Field(default="create_order")


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_GetOrderByConfirmationNumber(
    GetOrderByConfirmationNumberParams
):
    smb_tool_type: Literal["get_order_by_confirmation_number"] = Field(
        default="get_order_by_confirmation_number"
    )


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_GetClientOrders(GetClientOrdersParams):
    smb_tool_type: Literal["get_client_orders"] = Field(default="get_client_orders")


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_UpdateOrder(UpdateOrderParams):
    smb_tool_type: Literal["update_order"] = Field(default="update_order")


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_CancelOrder(CancelOrderParams):
    smb_tool_type: Literal["cancel_order"] = Field(default="cancel_order")


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_ScheduleGroupSession(ScheduleGroupSessionParams):
    smb_tool_type: Literal["schedule_group_session"] = Field(
        default="schedule_group_session"
    )


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_RegisterForGroupSession(RegisterForGroupSessionParams):
    smb_tool_type: Literal["register_for_group_session"] = Field(
        default="register_for_group_session"
    )


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_CancelGroupSessionRegistration(
    CancelGroupSessionRegistrationParams
):
    smb_tool_type: Literal["cancel_group_session_registration"] = Field(
        default="cancel_group_session_registration"
    )


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_UpdateGroupSessionSeats(UpdateGroupSessionSeatsParams):
    smb_tool_type: Literal["update_group_session_seats"] = Field(
        default="update_group_session_seats"
    )


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_CancelGroupSessionForAll(CancelGroupSessionForAllParams):
    smb_tool_type: Literal["cancel_group_session_for_all"] = Field(
        default="cancel_group_session_for_all"
    )


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_DeleteGroupSession(DeleteGroupSessionParams):
    smb_tool_type: Literal["delete_group_session"] = Field(
        default="delete_group_session"
    )


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_ListCalendarEvents(ListCalendarEventsParams):
    smb_tool_type: Literal["list_calendar_events"] = Field(
        default="list_calendar_events"
    )


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_UpdateCalendarEvent(UpdateCalendarEventParams):
    smb_tool_type: Literal["update_calendar_event"] = Field(
        default="update_calendar_event"
    )


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_CancelCalendarEvent(CancelCalendarEventParams):
    smb_tool_type: Literal["cancel_calendar_event"] = Field(
        default="cancel_calendar_event"
    )


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_RestoreCalendarEvent(RestoreCalendarEventParams):
    smb_tool_type: Literal["restore_calendar_event"] = Field(
        default="restore_calendar_event"
    )


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_DeleteCalendarEvent(DeleteCalendarEventParams):
    smb_tool_type: Literal["delete_calendar_event"] = Field(
        default="delete_calendar_event"
    )


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_ListCustomerFacingAgents(ListCustomerFacingAgentsParams):
    smb_tool_type: Literal["list_customer_facing_agents"] = Field(
        default="list_customer_facing_agents"
    )


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_GetAgentConfig(GetAgentConfigParams):
    smb_tool_type: Literal["get_agent_config"] = Field(default="get_agent_config")


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_ListAgentRules(ListAgentRulesParams):
    smb_tool_type: Literal["list_agent_rules"] = Field(default="list_agent_rules")


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_CreateAgentRule(CreateAgentRuleParams):
    smb_tool_type: Literal["create_agent_rule"] = Field(default="create_agent_rule")


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_UpdateAgentRule(UpdateAgentRuleParams):
    smb_tool_type: Literal["update_agent_rule"] = Field(default="update_agent_rule")


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_DeleteAgentRule(DeleteAgentRuleParams):
    smb_tool_type: Literal["delete_agent_rule"] = Field(default="delete_agent_rule")


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_ListTransferRules(ListTransferRulesParams):
    smb_tool_type: Literal["list_transfer_rules"] = Field(default="list_transfer_rules")


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_CreateTransferRule(CreateTransferRuleParams):
    smb_tool_type: Literal["create_transfer_rule"] = Field(
        default="create_transfer_rule"
    )


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_UpdateTransferRule(UpdateTransferRuleParams):
    smb_tool_type: Literal["update_transfer_rule"] = Field(
        default="update_transfer_rule"
    )


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_DeleteTransferRule(DeleteTransferRuleParams):
    smb_tool_type: Literal["delete_transfer_rule"] = Field(
        default="delete_transfer_rule"
    )


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_ListAgentProcedures(ListAgentProceduresParams):
    smb_tool_type: Literal["list_agent_procedures"] = Field(
        default="list_agent_procedures"
    )


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_ListAgentReferences(ListAgentReferencesParams):
    smb_tool_type: Literal["list_agent_references"] = Field(
        default="list_agent_references"
    )


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_GetConversationDetails(GetConversationDetailsParams):
    smb_tool_type: Literal["get_conversation_details"] = Field(
        default="get_conversation_details"
    )


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_CreateAgentProcedure(CreateAgentProcedureParams):
    smb_tool_type: Literal["create_agent_procedure"] = Field(
        default="create_agent_procedure"
    )


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_UpdateAgentProcedure(UpdateAgentProcedureParams):
    smb_tool_type: Literal["update_agent_procedure"] = Field(
        default="update_agent_procedure"
    )


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_DeleteAgentProcedure(DeleteAgentProcedureParams):
    smb_tool_type: Literal["delete_agent_procedure"] = Field(
        default="delete_agent_procedure"
    )


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_ListHolidays(ListHolidaysParams):
    smb_tool_type: Literal["list_holidays"] = Field(default="list_holidays")


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_ListKnowledgeGaps(ListKnowledgeGapsParams):
    smb_tool_type: Literal["list_knowledge_gaps"] = Field(default="list_knowledge_gaps")


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_AnswerKnowledgeGap(AnswerKnowledgeGapParams):
    smb_tool_type: Literal["answer_knowledge_gap"] = Field(
        default="answer_knowledge_gap"
    )


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_ListNewActivity(ListNewActivityParams):
    smb_tool_type: Literal["list_new_activity"] = Field(default="list_new_activity")


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_MarkActivityRead(MarkActivityReadParams):
    smb_tool_type: Literal["mark_activity_read"] = Field(default="mark_activity_read")


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_CreateHoliday(CreateHolidayParams):
    smb_tool_type: Literal["create_holiday"] = Field(default="create_holiday")


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_UpdateHoliday(UpdateHolidayParams):
    smb_tool_type: Literal["update_holiday"] = Field(default="update_holiday")


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_DeleteHoliday(DeleteHolidayParams):
    smb_tool_type: Literal["delete_holiday"] = Field(default="delete_holiday")


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_GetSchedule(GetScheduleParams):
    smb_tool_type: Literal["get_schedule"] = Field(default="get_schedule")


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_SubmitBusinessInfo(SubmitBusinessInfoParams):
    smb_tool_type: Literal["submit_business_info"] = Field(
        default="submit_business_info"
    )


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_UpdateBusinessInfo(UpdateBusinessInfoParams):
    smb_tool_type: Literal["update_business_info"] = Field(
        default="update_business_info"
    )


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_UpdateAgentConfig(UpdateAgentConfigParams):
    smb_tool_type: Literal["update_agent_config"] = Field(default="update_agent_config")


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_GetAnalyticsSummary(GetAnalyticsSummaryParams):
    smb_tool_type: Literal["get_analytics_summary"] = Field(
        default="get_analytics_summary"
    )


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_GetWorkspacePlan(GetWorkspacePlanParams):
    smb_tool_type: Literal["get_workspace_plan"] = Field(default="get_workspace_plan")


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_GetBookingPageSettings(GetBookingPageSettingsParams):
    smb_tool_type: Literal["get_booking_page_settings"] = Field(
        default="get_booking_page_settings"
    )


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_UpdateBookingPageSettings(UpdateBookingPageSettingsParams):
    smb_tool_type: Literal["update_booking_page_settings"] = Field(
        default="update_booking_page_settings"
    )


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_UpdateBookingPageAppearance(
    UpdateBookingPageAppearanceParams
):
    smb_tool_type: Literal["update_booking_page_appearance"] = Field(
        default="update_booking_page_appearance"
    )


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_GetBookingSlugStatus(GetBookingSlugStatusParams):
    smb_tool_type: Literal["get_booking_slug_status"] = Field(
        default="get_booking_slug_status"
    )


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_SmbConfirmChange(ConfirmChangeParams):
    smb_tool_type: Literal["smb_confirm_change"] = Field(default="smb_confirm_change")


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_SetBookingSlug(SetBookingSlugParams):
    smb_tool_type: Literal["set_booking_slug"] = Field(default="set_booking_slug")


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_ListClientInteractions(ListClientInteractionsParams):
    smb_tool_type: Literal["list_client_interactions"] = Field(
        default="list_client_interactions"
    )


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_CreateClientInteraction(CreateClientInteractionParams):
    smb_tool_type: Literal["create_client_interaction"] = Field(
        default="create_client_interaction"
    )


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_DeleteClientInteraction(DeleteClientInteractionParams):
    smb_tool_type: Literal["delete_client_interaction"] = Field(
        default="delete_client_interaction"
    )


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_ListLocations(ListLocationsParams):
    smb_tool_type: Literal["list_locations"] = Field(default="list_locations")


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_CreateLocation(CreateLocationParams):
    smb_tool_type: Literal["create_location"] = Field(default="create_location")


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_UpdateLocation(UpdateLocationParams):
    smb_tool_type: Literal["update_location"] = Field(default="update_location")


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_DeleteLocation(DeleteLocationParams):
    smb_tool_type: Literal["delete_location"] = Field(default="delete_location")


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_LeaveMessage(LeaveMessageParams):
    smb_tool_type: Literal["leave_message"] = Field(default="leave_message")


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_CreateServiceQuoteRequest(CreateServiceQuoteRequestParams):
    smb_tool_type: Literal["create_service_quote_request"] = Field(
        default="create_service_quote_request"
    )


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_CreateProductQuoteRequest(CreateProductQuoteRequestParams):
    smb_tool_type: Literal["create_product_quote_request"] = Field(
        default="create_product_quote_request"
    )


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_ReportKnowledgeGap(ReportKnowledgeGapParams):
    smb_tool_type: Literal["report_knowledge_gap"] = Field(
        default="report_knowledge_gap"
    )


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_OptInSmsReminder(OptInSmsReminderParams):
    smb_tool_type: Literal["opt_in_sms_reminder"] = Field(default="opt_in_sms_reminder")


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_OptOutSmsReminder(OptOutSmsReminderParams):
    smb_tool_type: Literal["opt_out_sms_reminder"] = Field(
        default="opt_out_sms_reminder"
    )


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_TriggerUserVerification(TriggerUserVerificationParams):
    smb_tool_type: Literal["trigger_user_verification"] = Field(
        default="trigger_user_verification"
    )


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_ValidateUserVerificationCode(
    ValidateUserVerificationCodeParams
):
    smb_tool_type: Literal["validate_user_verification_code"] = Field(
        default="validate_user_verification_code"
    )


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_OwnerListStaff(OwnerListStaffParams):
    smb_tool_type: Literal["owner_list_staff"] = Field(default="owner_list_staff")


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_OwnerListAssets(OwnerListAssetsParams):
    smb_tool_type: Literal["owner_list_assets"] = Field(default="owner_list_assets")


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_OwnerListLocations(OwnerListLocationsParams):
    smb_tool_type: Literal["owner_list_locations"] = Field(
        default="owner_list_locations"
    )


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_OwnerListServices(OwnerListServicesParams):
    smb_tool_type: Literal["owner_list_services"] = Field(default="owner_list_services")


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_OwnerListProducts(OwnerListProductsParams):
    smb_tool_type: Literal["owner_list_products"] = Field(default="owner_list_products")


# fernMode variant type for a shared-component member of SmbToolConfigParams
class SmbToolConfigParams_OwnerGetClientAppointments(OwnerGetClientAppointmentsParams):
    smb_tool_type: Literal["owner_get_client_appointments"] = Field(
        default="owner_get_client_appointments"
    )


# Union type for SmbToolConfigParams
# Pydantic selects the member by the value of its "smb_tool_type" field
SmbToolConfigParams = Annotated[
    Union[
        SmbToolConfigParams_SearchClients,
        SmbToolConfigParams_SendCustomEmail,
        SmbToolConfigParams_ListClients,
        SmbToolConfigParams_GetClientByPhone,
        SmbToolConfigParams_CreateClient,
        SmbToolConfigParams_UpdateClient,
        SmbToolConfigParams_DeleteClient,
        SmbToolConfigParams_ListStaff,
        SmbToolConfigParams_CreateStaff,
        SmbToolConfigParams_UpdateStaff,
        SmbToolConfigParams_DeleteStaff,
        SmbToolConfigParams_ListAssets,
        SmbToolConfigParams_CreateAsset,
        SmbToolConfigParams_UpdateAsset,
        SmbToolConfigParams_DeleteAsset,
        SmbToolConfigParams_ListServices,
        SmbToolConfigParams_CreateService,
        SmbToolConfigParams_UpdateService,
        SmbToolConfigParams_DeleteService,
        SmbToolConfigParams_ListProducts,
        SmbToolConfigParams_CreateProduct,
        SmbToolConfigParams_UpdateProduct,
        SmbToolConfigParams_DeleteProduct,
        SmbToolConfigParams_CheckServiceAvailability,
        SmbToolConfigParams_CreateClientAppointment,
        SmbToolConfigParams_GetClientAppointments,
        SmbToolConfigParams_GetAppointmentByConfirmationNumber,
        SmbToolConfigParams_CreateOrder,
        SmbToolConfigParams_GetOrderByConfirmationNumber,
        SmbToolConfigParams_GetClientOrders,
        SmbToolConfigParams_UpdateOrder,
        SmbToolConfigParams_CancelOrder,
        SmbToolConfigParams_ScheduleGroupSession,
        SmbToolConfigParams_RegisterForGroupSession,
        SmbToolConfigParams_CancelGroupSessionRegistration,
        SmbToolConfigParams_UpdateGroupSessionSeats,
        SmbToolConfigParams_CancelGroupSessionForAll,
        SmbToolConfigParams_DeleteGroupSession,
        SmbToolConfigParams_ListCalendarEvents,
        SmbToolConfigParams_UpdateCalendarEvent,
        SmbToolConfigParams_CancelCalendarEvent,
        SmbToolConfigParams_RestoreCalendarEvent,
        SmbToolConfigParams_DeleteCalendarEvent,
        SmbToolConfigParams_ListCustomerFacingAgents,
        SmbToolConfigParams_GetAgentConfig,
        SmbToolConfigParams_ListAgentRules,
        SmbToolConfigParams_CreateAgentRule,
        SmbToolConfigParams_UpdateAgentRule,
        SmbToolConfigParams_DeleteAgentRule,
        SmbToolConfigParams_ListTransferRules,
        SmbToolConfigParams_CreateTransferRule,
        SmbToolConfigParams_UpdateTransferRule,
        SmbToolConfigParams_DeleteTransferRule,
        SmbToolConfigParams_ListAgentProcedures,
        SmbToolConfigParams_ListAgentReferences,
        SmbToolConfigParams_GetConversationDetails,
        SmbToolConfigParams_CreateAgentProcedure,
        SmbToolConfigParams_UpdateAgentProcedure,
        SmbToolConfigParams_DeleteAgentProcedure,
        SmbToolConfigParams_ListHolidays,
        SmbToolConfigParams_ListKnowledgeGaps,
        SmbToolConfigParams_AnswerKnowledgeGap,
        SmbToolConfigParams_ListNewActivity,
        SmbToolConfigParams_MarkActivityRead,
        SmbToolConfigParams_CreateHoliday,
        SmbToolConfigParams_UpdateHoliday,
        SmbToolConfigParams_DeleteHoliday,
        SmbToolConfigParams_GetSchedule,
        SmbToolConfigParams_SubmitBusinessInfo,
        SmbToolConfigParams_UpdateBusinessInfo,
        SmbToolConfigParams_UpdateAgentConfig,
        SmbToolConfigParams_GetAnalyticsSummary,
        SmbToolConfigParams_GetWorkspacePlan,
        SmbToolConfigParams_GetBookingPageSettings,
        SmbToolConfigParams_UpdateBookingPageSettings,
        SmbToolConfigParams_UpdateBookingPageAppearance,
        SmbToolConfigParams_GetBookingSlugStatus,
        SmbToolConfigParams_SmbConfirmChange,
        SmbToolConfigParams_SetBookingSlug,
        SmbToolConfigParams_ListClientInteractions,
        SmbToolConfigParams_CreateClientInteraction,
        SmbToolConfigParams_DeleteClientInteraction,
        SmbToolConfigParams_ListLocations,
        SmbToolConfigParams_CreateLocation,
        SmbToolConfigParams_UpdateLocation,
        SmbToolConfigParams_DeleteLocation,
        SmbToolConfigParams_LeaveMessage,
        SmbToolConfigParams_CreateServiceQuoteRequest,
        SmbToolConfigParams_CreateProductQuoteRequest,
        SmbToolConfigParams_ReportKnowledgeGap,
        SmbToolConfigParams_OptInSmsReminder,
        SmbToolConfigParams_OptOutSmsReminder,
        SmbToolConfigParams_TriggerUserVerification,
        SmbToolConfigParams_ValidateUserVerificationCode,
        SmbToolConfigParams_OwnerListStaff,
        SmbToolConfigParams_OwnerListAssets,
        SmbToolConfigParams_OwnerListLocations,
        SmbToolConfigParams_OwnerListServices,
        SmbToolConfigParams_OwnerListProducts,
        SmbToolConfigParams_OwnerGetClientAppointments,
    ],
    Field(discriminator="smb_tool_type"),
]
# TypeAdapter for runtime validation of SmbToolConfigParams
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

SmbToolConfigParams_adapter: TypeAdapter[Any] = TypeAdapter(SmbToolConfigParams)


class SmbToolConfig(BaseModel):
    """SMB tool configuration that wraps SMB tool parameters.

    :param type: Tool type identifier, defaults to None
    :type type: SmbToolConfigType, optional
    :param name: name
    :type name: str
    :param description: Description of when the tool should be used and what it does., defaults to None
    :type description: str, optional
    :param response_timeout_secs: The maximum time in seconds to wait for the tool call to complete., defaults to None
    :type response_timeout_secs: int, optional
    :param disable_interruptions: DEPRECATED: use `interruption_mode` instead. If true, the user will not be able to interrupt the agent while this tool is running., defaults to None
    :type disable_interruptions: bool, optional
    :param interruption_mode: interruption_mode, defaults to None
    :type interruption_mode: ToolInterruptionMode, optional
    :param force_pre_tool_speech: DEPRECATED: use `pre_tool_speech` instead. If true, the agent will speak before the tool call., defaults to None
    :type force_pre_tool_speech: bool, optional
    :param pre_tool_speech: pre_tool_speech, defaults to None
    :type pre_tool_speech: PreToolSpeechMode, optional
    :param assignments: Configuration for extracting values from tool responses and assigning them to dynamic variables, defaults to None
    :type assignments: List[DynamicVariableAssignment], optional
    :param tool_call_sound: Predefined tool call sound type to play during tool execution. If not specified, no tool call sound will be played., defaults to None
    :type tool_call_sound: ToolCallSoundType, optional
    :param tool_call_sound_behavior: Determines how the tool call sound should be played., defaults to None
    :type tool_call_sound_behavior: ToolCallSoundBehavior, optional
    :param tool_error_handling_mode: Controls how tool errors are processed before being shared with the agent., defaults to None
    :type tool_error_handling_mode: ToolErrorHandlingMode, optional
    :param large_result_handling: How the agent receives a result too large to keep in the conversation. With enabled true, the agent sees a preview of a large result and reads the parts it needs; webhook and API integration tools then accept responses up to 2 MiB when the conversation has read_tool_result. With enabled false, the agent always gets the whole result, and webhook and API integration responses over 256 KiB fail. When omitted or null, a new tool gets enabled true and an update keeps the stored value. A tool returned with null behaves as enabled false., defaults to None
    :type large_result_handling: LargeResultHandling, optional
    :param human_description: User-facing tooltip for the procedure reference picker. Not sent to the LLM., defaults to None
    :type human_description: str, optional
    :param enabled: Whether this tool is enabled for the agent, defaults to None
    :type enabled: bool, optional
    :param params: params
    :type params: SmbToolConfigParams
    """

    type: Optional[SmbToolConfigType] = Field(
        default=None, description="Tool type identifier"
    )
    name: str
    description: Optional[str] = Field(
        default=None,
        description="Description of when the tool should be used and what it does.",
    )
    response_timeout_secs: Optional[int] = Field(
        default=None,
        description="The maximum time in seconds to wait for the tool call to complete.",
    )
    disable_interruptions: Optional[bool] = Field(
        default=None,
        description="DEPRECATED: use `interruption_mode` instead. If true, the user will not be able to interrupt the agent while this tool is running.",
    )
    interruption_mode: Optional[ToolInterruptionMode] = Field(default=None)
    force_pre_tool_speech: Optional[bool] = Field(
        default=None,
        description="DEPRECATED: use `pre_tool_speech` instead. If true, the agent will speak before the tool call.",
    )
    pre_tool_speech: Optional[PreToolSpeechMode] = Field(default=None)
    assignments: Optional[List[DynamicVariableAssignment]] = Field(
        default=None,
        description="Configuration for extracting values from tool responses and assigning them to dynamic variables",
    )
    tool_call_sound: Optional[ToolCallSoundType] = Field(
        default=None,
        description="Predefined tool call sound type to play during tool execution. If not specified, no tool call sound will be played.",
    )
    tool_call_sound_behavior: Optional[ToolCallSoundBehavior] = Field(
        default=None, description="Determines how the tool call sound should be played."
    )
    tool_error_handling_mode: Optional[ToolErrorHandlingMode] = Field(
        default=None,
        description="Controls how tool errors are processed before being shared with the agent.",
    )
    large_result_handling: Optional[LargeResultHandling] = Field(
        default=None,
        description="How the agent receives a result too large to keep in the conversation. With enabled true, the agent sees a preview of a large result and reads the parts it needs; webhook and API integration tools then accept responses up to 2 MiB when the conversation has read_tool_result. With enabled false, the agent always gets the whole result, and webhook and API integration responses over 256 KiB fail. When omitted or null, a new tool gets enabled true and an update keeps the stored value. A tool returned with null behaves as enabled false.",
    )
    human_description: Optional[str] = Field(
        default=None,
        description="User-facing tooltip for the procedure reference picker. Not sent to the LLM.",
    )
    enabled: Optional[bool] = Field(
        default=None, description="Whether this tool is enabled for the agent"
    )
    params: SmbToolConfigParams
