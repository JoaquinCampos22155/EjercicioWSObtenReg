class RegisterAllocator:
    def __init__(self, k=3):
        self.k = k
        self.regs = [None] * k  
        self.mem = {}           
        self.next = 0           

    def _find_reg_of(self, var):
        for i, v in enumerate(self.regs):
            if v == var:
                return i
        return None

    def get_register(self, var):
        i = self._find_reg_of(var)
        if i is not None:
            return i
        # hay libre?
        for i, v in enumerate(self.regs):
            if v is None:
                self.regs[i] = var
                return i
        # si no, derramar y asignar
        return self.spill_and_assign(var)

    def spill_and_assign(self, var):
        victim = self.next
        self.next = (self.next + 1) % self.k
        old = self.regs[victim]
        self.mem[old] = True
        self.regs[victim] = var
        return victim

    def __str__(self):
        rs = ", ".join(f"R{i+1}:{v}" for i, v in enumerate(self.regs))
        ms = ", ".join(sorted(self.mem.keys()))
        return f"[{rs}]  MEM{{{ms}}}"

allocator = RegisterAllocator()
print("a -> R", allocator.get_register('a')+1)
print("b -> R", allocator.get_register('b')+1)
print("c -> R", allocator.get_register('c')+1)
print("d -> R", allocator.get_register('d')+1)  
print(allocator)
