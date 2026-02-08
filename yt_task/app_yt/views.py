from django.http import HttpResponse
from django.template import loader
from django.shortcuts import redirect
from .models import vid, comment

def main(request):



    if request.method == "POST":

        if "vid_id" in request.POST:
            vid_id = request.POST.get("vid_id")
            action = request.POST.get("action")

            try:
                v = vid.objects.get(uid=vid_id)

                if action == "like":
                    v.likes += 1
                else:
                    v.likes -= 1
                v.save()

            except vid.DoesNotExist:
                pass

            return redirect("main")
        

        uid = request.POST.get("uid")
        title = request.POST.get("title")
        thumbnail = request.FILES.get("thumbnail")

        if uid and title and thumbnail:
            vid.objects.create(
                uid=uid,
                title=title,
                thumbnail=thumbnail,
                likes=0
            )

        return redirect('main')


    vids = vid.objects.all()
    template = loader.get_template('index.html')


    context = {
        'videos': vids
    }

    return HttpResponse(template.render(context, request))