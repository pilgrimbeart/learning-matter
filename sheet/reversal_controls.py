from reversal_read import *
control_tests=[tests[0],tests[1],tests[4]]
if __name__=='__main__':
    series('reversal_controls',[(*t,r) for t in control_tests for r in ['fast','discount']])
    with open('reversal_controls_read.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('seed ms first rule lesson draws initial_ms other_ms latest_advantage_ms'.split())
        for t in control_tests:
            for rule in ['fast','discount']:
                evaluate(w,t,rule,maps(*t,rule))
