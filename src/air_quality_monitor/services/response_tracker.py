from air_quality_monitor.models.institution_response import InstitutionResponse

def get_pending_responses(responses: list[InstitutionResponse]) -> list[InstitutionResponse]:
#Returns a list of InstitutionResponse objects that have not received a response yet.

    return [response for response in responses if not response.has_response]