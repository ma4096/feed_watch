import requests

class OllamaInterface:
    def __init__(self, address="http://localhost:11434", model="mistral:latest", system_prompt=None):

        self.address = address
        self.model = model
        self.system_prompt = system_prompt

        if self.test_model():
            print("Model is online")
        else:
            print("Model is not online!")


    def test_model(self):
        res = requests.get(self.address + "/api/tags").json()

        models = res["models"]
        for model in models:
            if model["name"] == self.model:
                return True
        return False

    def ask(self, user, system=None):
        content = {
            "model": self.model,
            "messages": [],
            "stream": False
        }

        if self.system_prompt is not None:
            content["messages"].append({
                "role": "system",
                "content": self.system_prompt
            })


        if system is not None:
            assert type(system) is str
            content["messages"].append({
                "role": "system",
                "content": system
            })

        content["messages"].append({
            "role": "user",
            "content": user
        })

        #print("Asking:", content)

        res = requests.post(
            self.address + "/api/chat",
            json=content
        )

        return res.json()

if __name__=="__main__":
    oi = OllamaInterface()

    print(oi.ask("How is the average weather in California?"))
