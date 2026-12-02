##
# File:  RunAssemblyTask.py
# Date:  23-Jun-2026
# Updates:
##
"""

This software was developed as part of the World Wide Protein Data Bank
Common Deposition and Annotation System Project

Copyright (c) 2016 wwPDB

This software is provided under a Creative Commons Attribution 3.0 Unported
License described at http://creativecommons.org/licenses/by/3.0/.

"""
__docformat__ = "restructuredtext en"
__author__ = "Zukang Feng"
__email__ = "zfeng@rcsb.rutgers.edu"
__license__ = "Creative Commons Attribution 3.0 Unported"
__version__ = "V0.07"

import os
import sys

from wwpdb.apps.workmanager.task_access.BaseClass import BaseClass


class RunAssemblyTask(BaseClass):
    def __init__(self, reqObj=None, entryList=None, assemblyType="as_is", verbose=False, log=sys.stderr):
        """
        """
        super(RunAssemblyTask, self).__init__(reqObj=reqObj, verbose=verbose, log=log)
        self.__entryList = entryList
        self.__assemblyType = assemblyType

    def run(self):
        """
        """
        self._setupGroupTaskPickle()
        self._runMultiProcess(classMethod="runMulti", inputDataList=self.__entryList)
        return self._getReturnMessage(self.__entryList, "_RunAssemblyTask", "Run annotation task for ")

    def runMulti(self, dataList, procName, optionsD, workingDir):  # pylint: disable=unused-argument
        """
        """
        rList = []
        for entry_id in dataList:
            self.__runSingle(entry_id)
            rList.append(entry_id)
        #
        return rList, rList, []

    def __runSingle(self, entry_id):
        modelFile = self._getExistingArchiveFileWithPickleMessage(entry_id, "model", "pdbx", "latest", "_RunAssemblyTask")
        if modelFile:
            updatedModelFile = self.__runAssemblyAssignment(entry_id, modelFile)
            if updatedModelFile:
                self._copyFileToArchiveDirectory(updatedModelFile, entry_id, "model", "pdbx", "next", "_RunAssemblyTask")
            #
        #

    def __runAssemblyAssignment(self, entry_id, inputFile):
        cifFilePath = os.path.join(self._sessionPath, entry_id + "_RunAssemblyTask.cif")
        logFilePath = os.path.join(self._sessionPath, "RunAssemblyTask_" + entry_id + ".log")
        clogFilePath = os.path.join(self._sessionPath, "RunAssemblyTask_command_" + entry_id + ".log")
        outputFileList = [cifFilePath, logFilePath, clogFilePath]
        #
        additionalOptions = {}
        additionalOptions["assembly_type"] = ( self.__assemblyType, "param")
        #
        self._dpUtilityApi(operator="annot-assembly-tasks", inputFileName=inputFile, outputFilePathList=outputFileList, \
                           options=additionalOptions, pickleFile=entry_id + "_RunAssemblyTask")
        #
        defaultErrMsg = ""
        if not os.access(cifFilePath, os.F_OK):
            defaultErrMsg = "Run assembly assignment task failed."
        #
        if self._processLogMessage(entry_id + "_RunAssemblyTask", outputFileList[1:], defaultErrMsg):
            return cifFilePath
        else:
            return ""
        #
