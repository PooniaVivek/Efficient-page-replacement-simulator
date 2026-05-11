"""
All page replacement algorithms are implemented here.
"""

def fifo(pages, frames):
    queue = []
    page_faults = 0
    steps = []

    for page in pages:
        fault = False
        if page not in queue:
            if len(queue) < frames:
                queue.append(page)
            else:
                queue.pop(0)
                queue.append(page)
            page_faults += 1
            fault = True
        steps.append({"page": page, "frames": queue.copy(), "fault": fault})
    return page_faults, steps

def lru(pages, frames):
    memory = []
    recent = []
    page_faults = 0
    steps = []

    for page in pages:
        fault = False
        if page not in memory:
            if len(memory) < frames:
                memory.append(page)
            else:
                # Replace least recently used
                lru_index = recent.index(min(recent))
                memory[lru_index] = page
                recent[lru_index] = 0
            page_faults += 1
            fault = True
        else:
            idx = memory.index(page)
            recent[idx] = 0
        # Update recency
        for i, mem in enumerate(memory):
            if mem != page:
                recent[i] += 1
        if len(recent) < len(memory):
            recent.append(0)
        steps.append({"page": page, "frames": memory.copy(), "fault": fault})
    return page_faults, steps

def optimal(pages, frames):
    memory = []
    page_faults = 0
    steps = []

    for i in range(len(pages)):
        page = pages[i]
        fault = False
        if page not in memory:
            if len(memory) < frames:
                memory.append(page)
            else:
                # Replace the page that will not be used soonest (or not at all)
                future = pages[i+1:]
                indexes = []
                for mem_page in memory:
                    if mem_page in future:
                        indexes.append(future.index(mem_page))
                    else:
                        indexes.append(float('inf'))
                replace_index = indexes.index(max(indexes))
                memory[replace_index] = page
            page_faults += 1
            fault = True
        steps.append({"page": page, "frames": memory.copy(), "fault": fault})
    return page_faults, steps