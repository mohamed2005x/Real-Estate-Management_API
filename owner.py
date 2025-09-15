class Owner:
    def __init__(self,owner_id,owner_name,prop_id):
        self.owner_id= owner_id
        self.owner_name= owner_name
        self.prop_id= prop_id
    def details(self):
        return f"owner_id: {self.owner_id}, owner_name: {self.owner_name}, prop_id: {self.prop_id}"