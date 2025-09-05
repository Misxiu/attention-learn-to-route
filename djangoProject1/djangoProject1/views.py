import pickle

import torch
from django.shortcuts import render
from django.template import RequestContext
from django.views.decorators.csrf import csrf_protect

from ReadNode import dataobj
from predict import predict, chuantong


def runoob(request):
    # obj = ReadNode(node_path=r'D:\map\bdnode.csv')
    data = dataobj.getNodeList()
    return render(request, 'test.html', {"data": data})


@csrf_protect
def getSelectedNode(request):
    strategy = None
    nodelist = []
    option = ""
    if request.POST:
        nodelist = request.POST['selectednodelist']
        option = request.POST['option']
        strategy = request.POST['strategy']
        pass
    nodelist = nodelist.split(",")
    option = option.split(",")
    nodelist = [int(x) for x in nodelist]
    option = [float(x) for x in option]

    pkldata = []
    for index in nodelist:
        x, y = dataobj.getCooByIndex(index)
        pkldata.append(x)
        pkldata.append(y)
        pass

    data = dataobj.getNodeList()

    if strategy == 'chuantong':
        tour = chuantong(pkldata)
        sortlist = []
        for i in tour:
            sortlist.append(nodelist[i])
            pass
        return render(request, "road.html",
                      {"option": option, "data": data, "road": sortlist, "strategy": 2})

    pkldata = torch.FloatTensor(pkldata)
    pkldata = torch.reshape(pkldata, (len(nodelist), 2))
    pkldata = [pkldata]
    with open('./tmp.pkl', 'wb') as f:
        pickle.dump(pkldata, f)
        pass

    tour, _ = predict()
    sortlist = [nodelist[0]]
    for i in tour[0]:
        sortlist.append(nodelist[i])
        pass
    sortlist.append(nodelist[-1])

    return render(request, "road.html", {"option": option, "data": data, "road": sortlist, "strategy": 1})


@csrf_protect
def test(request):
    strategy = request.POST['strategy']
    if strategy == 'both':
        return bothStrategy(request)
    else:
        return getSelectedNode(request)


def bothStrategy(request):
    strategy = None
    nodelist = []
    option = ""
    if request.POST:
        nodelist = request.POST['selectednodelist']
        option = request.POST['option']
        strategy = request.POST['strategy']
        pass
    nodelist = nodelist.split(",")
    option = option.split(",")
    nodelist = [int(x) for x in nodelist]
    option = [float(x) for x in option]

    pkldata = []
    for index in nodelist:
        x, y = dataobj.getCooByIndex(index)
        pkldata.append(x)
        pkldata.append(y)
        pass

    data = dataobj.getNodeList()

    tour = chuantong(pkldata)
    sortlist1 = []
    for i in tour:
        sortlist1.append(nodelist[i])
        pass

    pkldata = torch.FloatTensor(pkldata)
    pkldata = torch.reshape(pkldata, (len(nodelist), 2))
    pkldata = [pkldata]
    with open('./tmp.pkl', 'wb') as f:
        pickle.dump(pkldata, f)
        pass

    tour, _ = predict()
    sortlist = [nodelist[0]]
    for i in tour[0]:
        sortlist.append(nodelist[i])
        pass
    sortlist.append(nodelist[-1])

    return render(request, "111111.html", {"option": option, "data": data, "road1": sortlist, "road2": sortlist1})
