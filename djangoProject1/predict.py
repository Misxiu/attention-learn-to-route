import argparse
import parser
from math import sqrt

import eval


def predict():
    parser = argparse.ArgumentParser()
    parser.add_argument("--datasets", default="tmp.pkl", help="Filename of the dataset(s) to evaluate")
    parser.add_argument("-f", default=False, action='store_true', help="Set true to overwrite")
    parser.add_argument("-o", default=None, help="Name of the results file to write")
    parser.add_argument('--val_size', type=int, default=2000,
                        help='Number of instances used for reporting validation performance')
    parser.add_argument('--offset', type=int, default=0,
                        help='Offset where to start in dataset (default 0)')
    parser.add_argument('--eval_batch_size', type=int, default=1,  # 1024
                        help="Batch size to use during (baseline) evaluation")
    # parser.add_argument('--decode_type', type=str, default='greedy',
    #                     help='Decode type, greedy or sampling')
    parser.add_argument('--width', default=0, type=int, nargs='+',
                        help='Sizes of beam to use for beam search (or number of samples for sampling), '
                             '0 to disable (default), -1 for infinite')
    parser.add_argument('--decode_strategy', type=str, default="greedy",
                        help='Beam search (bs), Sampling (sample) or Greedy (greedy)')
    parser.add_argument('--softmax_temperature', type=int, default=1,
                        help="Softmax temperature (sampling or bs)")
    parser.add_argument('--model', default=r'D:\pythonProject\1\attention-learn-to-route\pretrained\tsp_10\epoch-82.pt',
                        type=str)
    parser.add_argument('--no_cuda', default=False, action='store_true', help='Disable CUDA')
    parser.add_argument('--no_progress_bar', default=False, action='store_true', help='Disable progress bar')
    parser.add_argument('--compress_mask', default=False, action='store_true', help='Compress mask into long')
    parser.add_argument('--max_calc_batch_size', type=int, default=10, help='Size for subbatches')
    parser.add_argument('--results_dir', default='results', help="Name of results directory")
    parser.add_argument('--multiprocessing', default=False, action='store_true',
                        help='Use multiprocessing to parallelize over multiple GPUs')

    opts = parser.parse_args(args=[])
    assert opts.o is None or (len(opts.datasets) == 1 and len(opts.width) <= 1), \
        "Cannot specify result filename with more than one dataset or more than one width"

    widths = [opts.width] if opts.width is not None else [0]
    tours = None
    costs = None
    for width in widths:
        for dataset_path in [opts.datasets]:
            costs, tours, _ = eval.eval_dataset(dataset_path, width, opts.softmax_temperature, opts)
            # eval.save_file(costs=costs, tours=tours)
            pass
        pass
    return tours, costs


def get_distance(aa, bb):
    return sqrt((aa[0] - bb[0]) ** 2 + (aa[1] - bb[1]) ** 2)


def chuantong(datalist):
    datalistt = []
    for i in range(0, len(datalist), 2):
        datalistt.append([datalist[i], datalist[i + 1]])
        pass
    datalist = datalistt
    start = datalist[0]
    end = datalist[-1]
    datalist = datalist[1:-1]
    pi = [start]
    while len(datalist):
        dis = 9999999
        preselect = datalist[0]
        start = pi[-1]
        for i in datalist:
            if dis > get_distance(start, i):
                dis = get_distance(start, i)
                preselect = i
                pass
            pass
        pi.append(preselect)
        datalist.remove(preselect)
        pass
    pi.append(end)
    pit = []
    for i in pi:
        pit.append(datalistt.index(i))
        pass
    pi = pit
    return pi


if __name__ == '__main__':
    predict()
