import json
import tornado.web


class BaseHandler(tornado.web.RequestHandler):


    def set_default_handler(self):
        self.set_header("Content-Type", "application/json")
        self.set_header("Access-Control-Allow_Origin", "*")
        self.set_header("Access-Control-Allow-Headers", "Content-Type")
        self.set_header("Access-Control-Allow-Methods", "GET,POST,PATCH,DELETE,OPTIONS")

    def options(self, *args, **kwargs):
        self.set_status(204)
        self.finish()

    def write_json(self, status_code: int, data: dict):
        self.set_status(status_code)
        self.write(json.dumps(data, default=str))

    def get_json_body(self):
        if not self.request.body:
            return {}
        return json.loads(self.request.body.decode("utf-8"))