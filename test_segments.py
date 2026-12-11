from types import SimpleNamespace
from segments import DormantSubscriber, UpgradeCandidate, HeavyViewer, OtherSubscriber

segments = [DormantSubscriber(), UpgradeCandidate(), HeavyViewer(), OtherSubscriber()]
test_user = SimpleNamespace(plan="bas", hours_watched_month=25, days_since_last_stream=1)

for seg in segments:
    if seg.matches(test_user):
        print("Matched segment:", seg.name)
        break