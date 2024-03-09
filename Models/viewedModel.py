class viewedModel:
    def __init__(self):
        self.eventListeners = {} #A dict to hold all the events we listen for.
    
    def add_event_listener(self, event, fn): #Each event can have multiple functions, if it already has one we append, otherwise we set to that function
        # try:
        #     self.eventListeners[event].append[fn]
        # except KeyError:
        #     self.eventListeners[event] = (fn)
        
        if event not in self.eventListeners:
            self.eventListeners[event] = [fn]
        else:
            self.eventListeners[event].append(fn)

    def trigger(self, event): #Trigger all the linked functions with a specific event
        if event in self.eventListeners:
            for fn in self.eventListeners[event]:
                fn(self)
    
    def triggerMainScreen(self, event): 
       """trigger the main screen event."""
       if event in self.eventListeners:
            for fn in self.eventListeners[event]:
                fn()
    