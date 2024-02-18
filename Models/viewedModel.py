class viewedModel:
    def __init__(self):
        self.eventListeners = {} #A dict to hold all the events we listen for.
    
    def add_event_listener(self, event, fn): #Each event can have multiple functions, if it already has one we append, otherwise we set to that function
        try:
            self.eventListeners[event].append[fn]
        except KeyError:
            self.eventListeners[event] = [fn]
    
    def trigger(self, event): #Trigger all the linked functions with a specific event
        if event not in self.eventListeners.keys():
            return 
        else:
            for i in self.eventListeners[event]: 
                i(self)
    