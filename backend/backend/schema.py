import graphene
from events.schema import Query as EventsQuery, Mutation as EventsMutation

class Query(EventsQuery, graphene.ObjectType):
    pass

class Mutation(EventsMutation, graphene.ObjectType):
    pass

schema = graphene.Schema(query=Query, mutation=Mutation)
