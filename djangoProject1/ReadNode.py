import pandas as pd


class ReadNode:
    def __init__(self, node_path):
        df = pd.read_csv(node_path)
        data = df.values
        self.nodelist = []
        for i in range(len(data)):
            self.nodelist.append([data[i][1], data[i][2]])
            pass
        pass

    def getNodeList(self):
        return self.nodelist

    def getCooByIndex(self, index):
        return self.nodelist[index][0], self.nodelist[index][1]


dataobj = ReadNode(node_path=r'D:\map\bdnode.csv')
if __name__ == '__main__':
    # data = [torch.FloatTensor(50, 2).uniform_(0, 1) for i in range(1000)]
    obj = ReadNode(node_path=r'D:\map\bdnode.csv')
