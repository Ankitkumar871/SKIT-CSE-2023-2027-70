from transformers import AutoTokenizer, AutoModelForCausalLM
import torch
from .config import QWEN_MODEL_ID

class LocalQwen:
    def __init__(self):
        self.tokenizer=AutoTokenizer.from_pretrained(QWEN_MODEL_ID, trust_remote_code=True)
        self.model=AutoModelForCausalLM.from_pretrained(QWEN_MODEL_ID, torch_dtype="auto", device_map="auto", trust_remote_code=True)
    def generate(self,prompt,max_new_tokens=256):
        inputs=self.tokenizer(prompt,return_tensors="pt").to(self.model.device)
        with torch.no_grad():
            output=self.model.generate(**inputs,max_new_tokens=max_new_tokens,do_sample=True,temperature=0.4,top_p=0.85)
        return self.tokenizer.decode(output[0][inputs["input_ids"].shape[1]:],skip_special_tokens=True).strip()
